import importlib.util
import json
from pathlib import Path
import shutil
import unittest
import uuid
from pypdf import PdfReader
import fitz

ROOT = Path(__file__).resolve().parents[1]
spec = importlib.util.spec_from_file_location("guide_renderer", ROOT / "tools/render_guide.py")
guide = importlib.util.module_from_spec(spec)
spec.loader.exec_module(guide)


class GuideTests(unittest.TestCase):
    def setUp(self):
        (ROOT / ".tmp").mkdir(exist_ok=True)
        self.folder = ROOT / ".tmp" / ("guide-test-" + uuid.uuid4().hex)
        self.folder.mkdir()
        shutil.copytree(ROOT / "templates/design", self.folder, dirs_exist_ok=True)

    def tearDown(self):
        shutil.rmtree(self.folder)

    def update(self, file, mutator):
        dest = self.folder / file
        value = json.loads(dest.read_text(encoding="utf-8"))
        mutator(value)
        dest.write_text(json.dumps(value), encoding="utf-8")

    def test_pdf_and_svg_render_with_all_instructions_and_safe_text(self):
        self.update("guide.json", lambda d: d["steps"][0].update(
            instruction="Insert F1 <carefully> & inspect the connection. " * 12))
        output = guide.render(self.folder)
        reader = PdfReader(output)
        self.assertGreaterEqual(len(reader.pages), 2)
        text = "\n".join(p.extract_text() for p in reader.pages)
        self.assertIn("template-not-a-buildable-design", text)
        self.assertIn("Insert F1 <carefully> & inspect", text)
        self.assertIn("Check", text)
        self.assertIn("01 / 0", text)
        svg = (self.folder / "diagrams/step-01.svg").read_text()
        self.assertIn("<polygon", svg)
        with fitz.open(output) as doc:
            for page in doc:
                for block in page.get_text("blocks"):
                    self.assertGreaterEqual(block[0], 0)
                    self.assertLessEqual(block[2], page.rect.width)
                    self.assertGreaterEqual(block[1], 0)
                    self.assertLessEqual(block[3], page.rect.height)

    def test_parts_omission_reuse_and_unknown_codes_are_rejected(self):
        for changed in [
            [{"code": "F1", "quantity": 2}],
            [{"code": "unknown", "quantity": 1}],
            []
        ]:
            self.update("guide.json", lambda d: d["steps"][0].update(parts=changed))
            with self.assertRaises(ValueError):
                guide.prepare(self.folder, "Helvetica")

    def test_diagram_bounds_arrow_and_label_fit_are_validated(self):
        for shape in [
            {"type": "rect", "x": 470, "y": 1, "width": 20, "height": 20},
            {"type": "roundrect", "x": 470, "y": 1, "width": 20, "height": 20},
            {"type": "circle", "cx": 0, "cy": 0, "r": 20},
            {"type": "ellipse", "cx": 5, "cy": 5, "rx": 10, "ry": 5},
            {"type": "polygon", "points": [[0, 0], [10, 0], [500, 10]]},
            {"type": "polyline", "points": [[10, 10], [10, 10]], "arrow": True},
            {"type": "badge", "x": 470, "y": 10, "text": "TOO LONG"},
            {"type": "hole_grid", "x": 450, "y": 10, "cols": 7, "rows": 5, "pitch": 16},
            {"type": "text", "x": 475, "y": 20, "text": "Too long", "size": 12},
            {"type": "line", "x1": 0, "y1": 0, "x2": 0, "y2": 0, "arrow": True},
            {"type": "line", "x1": 10, "y1": 10, "x2": float("nan"), "y2": 20},
            {"type": "banana"}
        ]:
            with self.assertRaises((ValueError, KeyError)):
                guide.validate_diagram({"width": 480, "height": 200, "primitives": [shape]})

    def test_diagram_paths_cannot_escape_design(self):
        self.update("guide.json", lambda d: d["steps"][0].update(diagram="../outside.json"))
        with self.assertRaisesRegex(ValueError, "inside the design"):
            guide.prepare(self.folder, "Helvetica")

    def test_inventory_compliance_gate_enforces_realistic_stock(self):
        inv_file = self.folder / "inv.json"
        inv_file.write_text(json.dumps({
            "schema_version": 1,
            "sources": [],
            "imports": [],
            "parts": [
                {"id": "frame-5x7", "name": "Frame", "category": "frames", "identity_status": "inferred",
                 "lots": [{"import_id": "a", "quantity": 2, "quantity_basis": "printed", "source_id": "s", "location": "l"}]},
                {"id": "unknown-only", "name": "Unknown", "category": "pins", "identity_status": "inferred",
                 "lots": [{"import_id": "a", "quantity": None, "quantity_basis": "unknown", "source_id": "s", "location": "l"}]}
            ]
        }), encoding="utf-8")

        # Valid authored design passes
        guide.check_inventory_compliance(
            {"origin": "authored", "requirements": [{"code": "F1", "quantity": 2, "part_id": "frame-5x7"}]},
            inv_file,
        )
        # Shortage fails
        with self.assertRaisesRegex(ValueError, "shortage"):
            guide.check_inventory_compliance(
                {"origin": "authored", "requirements": [{"code": "F1", "quantity": 3, "part_id": "frame-5x7"}]},
                inv_file,
            )
        # Unmapped missing part fails in authored design
        with self.assertRaisesRegex(ValueError, "unmapped"):
            guide.check_inventory_compliance(
                {"origin": "authored", "requirements": [{"code": "X1", "quantity": 1, "part_id": None}]},
                inv_file,
            )
        # Unknown-only lot fails in authored design
        with self.assertRaisesRegex(ValueError, "zero known stock"):
            guide.check_inventory_compliance(
                {"origin": "authored", "requirements": [{"code": "U1", "quantity": 1, "part_id": "unknown-only"}]},
                inv_file,
            )
        # Imported design allows unmapped row when within mapped ceilings
        guide.check_inventory_compliance(
            {"origin": "imported", "requirements": [
                {"code": "F1", "quantity": 2, "part_id": "frame-5x7"},
                {"code": "X1", "quantity": 1, "part_id": None},
            ]},
            inv_file,
        )

    def test_rich_publication_pdf_and_primitives_render_cleanly(self):
        hero = {
            "width": 440,
            "height": 180,
            "primitives": [
                {"type": "roundrect", "x": 10, "y": 10, "width": 420, "height": 160, "rx": 8, "fill": "#f4f7f9", "stroke": "#d7e2e8"},
                {"type": "polygon", "points": [[80, 120], [160, 80], [220, 110], [140, 150]], "fill": "#167c80", "stroke": "#183447"},
                {"type": "ellipse", "cx": 300, "cy": 95, "rx": 30, "ry": 18, "fill": "#d97724", "stroke": "#183447"},
                {"type": "polyline", "points": [[220, 110], [260, 95], [270, 95]], "stroke": "#183447", "width": 2, "arrow": True},
                {"type": "badge", "x": 22, "y": 20, "text": "HERO VIEW", "fill": "#167c80"},
                {"type": "hole_grid", "x": 340, "y": 40, "cols": 7, "rows": 5, "pitch": 10, "highlights": [{"col": 0, "row": 0, "fill": "#d97724"}], "x_labels": ["0", "", "", "", "", "", "6"], "y_labels": ["0", "", "2", "", "4"]},
            ]
        }
        (self.folder / "diagrams/hero.json").write_text(json.dumps(hero), encoding="utf-8")
        self.update("guide.json", lambda d: d.update({
            "kicker": "DEMO MODEL / ILLUSTRATED GUIDE",
            "workflow_steps": "FIND PARTS -> FOLLOW STEPS -> CHECK",
            "hero_diagram": "diagrams/hero.json",
            "hero_badge": "COMPLETED LAYOUT",
            "hero_caption": "Schematic preview only.",
            "summary_highlights": {"heading": "1 assembly step", "text": "Visual part cards & hole map"},
            "how_to_read": "Gray = prior parts, orange/teal = new parts.",
            "before_starting": "Verify frame hole counts before assembling.",
            "disclaimer": "Prototype diagram; no CAD validation claimed.",
            "part_visuals": {"F1": {"label": "5 x 7 frame", "note": "Count holes physically"}},
            "part_groups": [{
                "title": "Sort mechanical parts",
                "subtitle": "Verify against stock before building.",
                "codes": ["F1"],
                "axle_ruler": [{"code": "A3", "length_l": 3, "quantity": 1}],
                "note": "Ruler is 1:1 true scale at 100% print."
            }],
            "steps": [{
                "title": "Mount frame",
                "summary": "First structural frame.",
                "parts": [{"code": "F1", "quantity": 1}],
                "axle_sequence": {"from_label": "INSIDE", "to_label": "OUTSIDE", "items": [{"index": 1, "code": "F1", "role": "Frame"}]},
                "diagrams": [{"diagram": "diagrams/step-01.json", "caption": "Step view"}],
                "instructions": ["Hold frame upright.", "Check hole alignment."],
                "table": {"title": "Control table", "headers": ["Input", "Action"], "rows": [["Forward", "Move"]]},
                "check": "Frame sits flat without twist."
            }],
            "final_summary": {
                "title": "Final check and parts summary",
                "rows": [{"part": "F1 - frame", "total": "1", "distribution": "Main chassis"}],
                "pre_run_check": "Confirm all connections.",
                "limitations": "Schematic prototype only.",
                "references": ["Inventory parts.json"]
            }
        }))
        output = guide.render(self.folder, skip_inventory_check=True)
        reader = PdfReader(output)
        self.assertGreaterEqual(len(reader.pages), 4)
        full_text = "\n".join(p.extract_text() for p in reader.pages)
        self.assertIn("HERO VIEW", full_text)
        self.assertIn("TRUE-SCALE 1:1 AXLE RULER", full_text)
        self.assertIn("Final check and parts summary", full_text)
        hero_svg = (self.folder / "diagrams/hero.svg").read_text(encoding="utf-8")
        self.assertIn("<ellipse", hero_svg)
        self.assertIn("<polyline", hero_svg)

    def test_unicode_requires_a_covering_font_and_renders_turkish(self):
        self.update("guide.json", lambda d: d.update(title="Türkçe yapım: şasi, dişli ve güç"))
        with self.assertRaisesRegex(ValueError, "Non-ASCII"):
            guide.prepare(self.folder, "Helvetica")
        normal = Path("C:/Windows/Fonts/arial.ttf")
        bold = Path("C:/Windows/Fonts/arialbd.ttf")
        if not normal.exists():
            normal = Path("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf")
            bold = normal.with_name("DejaVuSans-Bold.ttf")
        if not normal.exists() or not bold.exists():
            self.fail("Unicode rendering test needs Arial or DejaVu Sans fonts")
        output = guide.render(self.folder, normal, bold)
        self.assertIn("Türkçe yapım", PdfReader(output).pages[0].extract_text())


if __name__ == "__main__":
    unittest.main()
