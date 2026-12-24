"""Render an editable brick guide source into a publication-grade PDF and matching SVG diagrams."""
from __future__ import annotations
import argparse
import base64
from collections import Counter
from html import escape
import io
import json
import math
from pathlib import Path
import re
import uuid

from reportlab.lib import colors
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.utils import ImageReader
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.pdfgen import canvas as pdfcanvas
from reportlab.platypus import (
    Flowable,
    KeepTogether,
    LongTable,
    PageBreak,
    Paragraph,
    SimpleDocTemplate,
    Spacer,
    Table,
    TableStyle,
)

WIDTH, HEIGHT = 480, 280
CONTENT_WIDTH = A4[0] - 84  # 42pt margins on left & right
ACCENT = "#167c80"
ACCENT_SOFT = "#e4f1f2"
ORANGE = "#d97724"
INK = "#183447"
MUTED = "#647580"
CARD_BG = "#f4f7f9"
CARD_BORDER = "#d7e2e8"
AMBER_BG = "#fdf4e7"
AMBER_BORDER = "#efd6b1"
AMBER_INK = "#6e4b1c"
MM_TO_PT = 72.0 / 25.4
STUD_PT = 8.0 * MM_TO_PT  # 1L = 8 mm true-scale


def load(file):
    return json.loads(Path(file).read_text(encoding="utf-8"))


def text(value, label):
    if not isinstance(value, str) or not value.strip():
        raise ValueError(label + " must be nonempty text")
    return value


def count(value):
    if type(value) is not int or value <= 0:
        raise ValueError("Part quantities must be positive integers")
    return value


def number(value):
    if type(value) not in (int, float) or not math.isfinite(value):
        raise ValueError("Diagram coordinates must be finite numbers")
    return float(value)


def color(value):
    if not isinstance(value, str) or not re.fullmatch(r"#[0-9a-fA-F]{6}", value):
        raise ValueError("Diagram colors must be #RRGGBB")
    return value


def within(x, y, w, h, width, height):
    if min(x, y, w, h) < -1e-6 or x + w > width + 1e-6 or y + h > height + 1e-6:
        raise ValueError("Diagram primitive extends outside its canvas")


def find_inventory(folder: Path, explicit: Path | None = None) -> Path | None:
    if explicit is not None:
        target = Path(explicit).resolve()
        if not target.is_file():
            raise ValueError("Inventory file not found: " + str(target))
        return target
    folder = Path(folder).resolve()
    if folder.parent.name == "designs":
        candidate = folder.parent.parent / "inventory" / "parts.json"
        if candidate.is_file():
            return candidate
    return None


def find_repo_root(folder: Path, inventory_path: Path | None = None) -> Path:
    if inventory_path is not None and inventory_path.parent.name == "inventory":
        return inventory_path.parent.parent.resolve()
    folder = Path(folder).resolve()
    if folder.parent.name == "designs":
        return folder.parent.parent.resolve()
    return folder


def check_inventory_compliance(parts: dict, inventory_path: Path) -> None:
    inv = load(inventory_path)
    if inv.get("schema_version") != 1 or not isinstance(inv.get("parts"), list):
        raise ValueError("Invalid inventory file: " + str(inventory_path))
    known_by_id: dict[str, int] = {}
    unknown_by_id: dict[str, bool] = {}
    for part in inv["parts"]:
        pid = part["id"]
        known = 0
        has_unk = False
        for lot in part.get("lots", []):
            qty = lot.get("quantity")
            if qty is None:
                has_unk = True
            else:
                known += int(qty)
        known_by_id[pid] = known
        unknown_by_id[pid] = has_unk

    origin = parts.get("origin", "authored")
    if origin not in ("authored", "imported"):
        raise ValueError("Invalid design origin: " + str(origin))
    strict = origin != "imported"

    required_by_id: Counter[str] = Counter()
    for row in parts.get("requirements", []):
        pid = row.get("part_id")
        qty = count(row["quantity"])
        if pid is None:
            if strict:
                raise ValueError(
                    f"Authored design cannot require unmapped/missing part: {row['code']}"
                )
            continue
        if pid not in known_by_id:
            raise ValueError(f"Unknown inventory part_id: {pid}")
        required_by_id[pid] += qty

    for pid, req_total in required_by_id.items():
        known = known_by_id[pid]
        has_unk = unknown_by_id[pid]
        if strict and known == 0:
            raise ValueError(f"Part {pid} has zero known stock (unknown-only lot)")
        if (strict or not has_unk) and req_total > known:
            raise ValueError(
                f"Inventory shortage for {pid}: required {req_total}, owned {known}"
            )


def resolve_asset_path(src: str, base_folder: Path, repo_root: Path) -> Path:
    raw = Path(text(src, "Asset path"))
    if raw.is_absolute():
        raise ValueError("Asset paths must be relative: " + src)
    base_resolved = base_folder.resolve()
    root_resolved = repo_root.resolve()
    candidates = [(base_resolved / raw).resolve(), (root_resolved / raw).resolve()]
    for cand in candidates:
        if cand.is_relative_to(root_resolved) and cand.is_file():
            return cand
    # Check whether the path tried to escape the repo root
    for cand in candidates:
        if not cand.is_relative_to(root_resolved):
            raise ValueError("Asset path escapes repository: " + src)
    raise ValueError("Asset file not found: " + src)


def load_cropped_image_bytes(src_path: Path, crop=None) -> tuple[bytes, int, int]:
    from PIL import Image

    with Image.open(src_path) as img:
        img = img.convert("RGBA")
        iw, ih = img.size
        if crop is not None:
            if not isinstance(crop, list) or len(crop) != 4:
                raise ValueError("Image crop must be [x, y, width, height]")
            cx, cy, cw, ch = [number(v) for v in crop]
            if cw <= 0 or ch <= 0:
                raise ValueError("Image crop width and height must be positive")
            # Interpret normalized 0..1 coordinates when all values <= 1.0
            if max(cx, cy, cw, ch) <= 1.0:
                left = int(round(cx * iw))
                top = int(round(cy * ih))
                right = int(round((cx + cw) * iw))
                bottom = int(round((cy + ch) * ih))
            else:
                left, top = int(round(cx)), int(round(cy))
                right, bottom = int(round(cx + cw)), int(round(cy + ch))
            if left < 0 or top < 0 or right > iw or bottom > ih or right <= left or bottom <= top:
                raise ValueError("Image crop extends outside source image bounds")
            img = img.crop((left, top, right, bottom))
        buf = io.BytesIO()
        img.save(buf, format="PNG")
        return buf.getvalue(), img.size[0], img.size[1]


def arrow_points(p):
    x1, y1, x2, y2 = [p[k] for k in ("x1", "y1", "x2", "y2")]
    angle = math.atan2(y2 - y1, x2 - x1)
    return [
        (x2, y2),
        (x2 - 7 * math.cos(angle) + 3 * math.sin(angle), y2 - 7 * math.sin(angle) - 3 * math.cos(angle)),
        (x2 - 7 * math.cos(angle) - 3 * math.sin(angle), y2 - 7 * math.sin(angle) + 3 * math.cos(angle)),
    ]


def hole_grid_bounds(p):
    cols, rows = int(p["cols"]), int(p["rows"])
    pitch = number(p["pitch"])
    x, y = number(p["x"]), number(p["y"])
    pad = pitch * 0.5
    return x, y, cols * pitch + pad * 2, rows * pitch + pad * 2, pad


def validate_diagram(diagram, font="Helvetica", base_folder: Path | None = None, repo_root: Path | None = None):
    width, height = number(diagram["width"]), number(diagram["height"])
    if not 0 < width <= WIDTH or not 0 < height <= HEIGHT:
        raise ValueError("Diagram must fit within 480 x 280 points")
    if not isinstance(diagram.get("primitives"), list) or not diagram["primitives"]:
        raise ValueError("Diagram needs primitives")
    for p in diagram["primitives"]:
        kind = p["type"]
        for key in ("fill", "stroke", "text_color", "frame_fill", "frame_stroke"):
            if key in p:
                color(p[key])
        if kind == "rect":
            within(*[number(p[k]) for k in ("x", "y", "width", "height")], width, height)
        elif kind == "roundrect":
            x, y, w, h = [number(p[k]) for k in ("x", "y", "width", "height")]
            rx = number(p.get("rx", 6))
            if rx < 0:
                raise ValueError("roundrect rx must be non-negative")
            within(x, y, w, h, width, height)
        elif kind == "circle":
            cx, cy, r = [number(p[k]) for k in ("cx", "cy", "r")]
            within(cx - r, cy - r, 2 * r, 2 * r, width, height)
        elif kind == "ellipse":
            cx, cy, rx, ry = [number(p[k]) for k in ("cx", "cy", "rx", "ry")]
            if rx <= 0 or ry <= 0:
                raise ValueError("Ellipse radii must be positive")
            within(cx - rx, cy - ry, 2 * rx, 2 * ry, width, height)
        elif kind == "line":
            x1, y1, x2, y2 = [number(p[k]) for k in ("x1", "y1", "x2", "y2")]
            within(min(x1, x2), min(y1, y2), abs(x2 - x1), abs(y2 - y1), width, height)
            if not 0 < number(p.get("width", 1)) <= 12:
                raise ValueError("Invalid line width")
            if p.get("arrow"):
                if (x1, y1) == (x2, y2):
                    raise ValueError("Arrow cannot have zero length")
                for x, y in arrow_points(p):
                    within(x, y, 0, 0, width, height)
        elif kind in ("polygon", "polyline"):
            pts = p.get("points")
            min_pts = 3 if kind == "polygon" else 2
            if not isinstance(pts, list) or len(pts) < min_pts:
                raise ValueError(f"{kind} requires at least {min_pts} points")
            for pt in pts:
                if not isinstance(pt, list) or len(pt) != 2:
                    raise ValueError(f"{kind} points must be [x, y] pairs")
                within(number(pt[0]), number(pt[1]), 0, 0, width, height)
            if kind == "polyline":
                if not 0 < number(p.get("width", 1)) <= 12:
                    raise ValueError("Invalid polyline width")
                if p.get("arrow"):
                    x1, y1 = number(pts[-2][0]), number(pts[-2][1])
                    x2, y2 = number(pts[-1][0]), number(pts[-1][1])
                    if (x1, y1) == (x2, y2):
                        raise ValueError("Arrow cannot have zero length")
                    for ax, ay in arrow_points({"x1": x1, "y1": y1, "x2": x2, "y2": y2}):
                        within(ax, ay, 0, 0, width, height)
        elif kind == "text":
            label = text(p["text"], "Diagram label")
            x, y, size = number(p["x"]), number(p["y"]), number(p.get("size", 10))
            if not 5 <= size <= 24:
                raise ValueError("Diagram label size must be 5..24")
            within(x, y - size, pdfmetrics.stringWidth(label, font, size), size * 1.3, width, height)
        elif kind == "badge":
            label = text(p["text"], "Badge label")
            x, y = number(p["x"]), number(p["y"])
            size = number(p.get("size", 8))
            if not 5 <= size <= 16:
                raise ValueError("Badge text size must be 5..16")
            px = number(p.get("padding_x", 6))
            py = number(p.get("padding_y", 3))
            bw = pdfmetrics.stringWidth(label, font, size) + 2 * px
            bh = size + 2 * py
            within(x, y, bw, bh, width, height)
        elif kind == "hole_grid":
            cols, rows = p.get("cols"), p.get("rows")
            if type(cols) is not int or type(rows) is not int or cols < 1 or rows < 1:
                raise ValueError("hole_grid cols and rows must be positive integers")
            pitch = number(p["pitch"])
            if pitch <= 0:
                raise ValueError("hole_grid pitch must be positive")
            gx, gy, gw, gh, _ = hole_grid_bounds(p)
            within(gx, gy, gw, gh, width, height)
            for h in p.get("highlights", []):
                hc, hr = h.get("col"), h.get("row")
                if type(hc) is not int or type(hr) is not int or not (0 <= hc < cols and 0 <= hr < rows):
                    raise ValueError("hole_grid highlight out of bounds")
                if "fill" in h:
                    color(h["fill"])
                if "stroke" in h:
                    color(h["stroke"])
        elif kind == "image":
            x, y, w, h = [number(p[k]) for k in ("x", "y", "width", "height")]
            if w <= 0 or h <= 0:
                raise ValueError("Image width and height must be positive")
            within(x, y, w, h, width, height)
            if base_folder is not None and repo_root is not None:
                asset = resolve_asset_path(p["src"], base_folder, repo_root)
                if "crop" in p:
                    crop = p["crop"]
                    if not isinstance(crop, list) or len(crop) != 4:
                        raise ValueError("Image crop must be [x, y, width, height]")
                    load_cropped_image_bytes(asset, crop)
            else:
                text(p.get("src"), "Image src")
        else:
            raise ValueError("Unsupported diagram primitive: " + str(kind))
    return diagram


def diagram_svg(diagram, font="Helvetica", base_folder: Path | None = None, repo_root: Path | None = None):
    width, height = diagram["width"], diagram["height"]
    lines = [f'<svg xmlns="http://www.w3.org/2000/svg" width="{width}" height="{height}" viewBox="0 0 {width} {height}">']
    for p in diagram["primitives"]:
        kind = p["type"]
        fill = p.get("fill", "#ffffff")
        stroke = p.get("stroke", INK)
        sw = p.get("stroke_width", p.get("width", 1))
        if kind == "rect":
            lines.append(
                f'<rect x="{p["x"]}" y="{p["y"]}" width="{p["width"]}" height="{p["height"]}" '
                f'fill="{fill}" stroke="{stroke}" stroke-width="{p.get("stroke_width", 1)}"/>'
            )
        elif kind == "roundrect":
            rx = p.get("rx", 6)
            lines.append(
                f'<rect x="{p["x"]}" y="{p["y"]}" width="{p["width"]}" height="{p["height"]}" '
                f'rx="{rx}" ry="{rx}" fill="{fill}" stroke="{stroke}" stroke-width="{p.get("stroke_width", 1)}"/>'
            )
        elif kind == "circle":
            lines.append(
                f'<circle cx="{p["cx"]}" cy="{p["cy"]}" r="{p["r"]}" fill="{fill}" stroke="{stroke}" stroke-width="{p.get("stroke_width", 1)}"/>'
            )
        elif kind == "ellipse":
            lines.append(
                f'<ellipse cx="{p["cx"]}" cy="{p["cy"]}" rx="{p["rx"]}" ry="{p["ry"]}" '
                f'fill="{fill}" stroke="{stroke}" stroke-width="{p.get("stroke_width", 1)}"/>'
            )
        elif kind == "line":
            lines.append(
                f'<line x1="{p["x1"]}" y1="{p["y1"]}" x2="{p["x2"]}" y2="{p["y2"]}" stroke="{stroke}" stroke-width="{sw}"/>'
            )
            if p.get("arrow"):
                points = " ".join(f"{x},{y}" for x, y in arrow_points(p))
                lines.append(f'<polygon points="{points}" fill="{stroke}"/>')
        elif kind == "polygon":
            points = " ".join(f"{pt[0]},{pt[1]}" for pt in p["points"])
            lines.append(
                f'<polygon points="{points}" fill="{fill}" stroke="{stroke}" stroke-width="{p.get("stroke_width", 1)}"/>'
            )
        elif kind == "polyline":
            points = " ".join(f"{pt[0]},{pt[1]}" for pt in p["points"])
            lines.append(
                f'<polyline points="{points}" fill="none" stroke="{stroke}" stroke-width="{sw}" stroke-linejoin="round" stroke-linecap="round"/>'
            )
            if p.get("arrow"):
                pts = arrow_points({"x1": p["points"][-2][0], "y1": p["points"][-2][1], "x2": p["points"][-1][0], "y2": p["points"][-1][1]})
                apts = " ".join(f"{x},{y}" for x, y in pts)
                lines.append(f'<polygon points="{apts}" fill="{stroke}"/>')
        elif kind == "badge":
            label = p["text"]
            size = p.get("size", 8)
            px = p.get("padding_x", 6)
            py = p.get("padding_y", 3)
            bw = pdfmetrics.stringWidth(label, font, size) + 2 * px
            bh = size + 2 * py
            bfill = p.get("fill", ACCENT)
            tcol = p.get("text_color", "#ffffff")
            lines.append(f'<rect x="{p["x"]}" y="{p["y"]}" width="{bw:.1f}" height="{bh:.1f}" rx="{bh/2:.1f}" ry="{bh/2:.1f}" fill="{bfill}"/>')
            lines.append(f'<text x="{p["x"] + px}" y="{p["y"] + py + size * 0.85:.1f}" font-family="sans-serif" font-weight="bold" font-size="{size}" fill="{tcol}">{escape(label)}</text>')
        elif kind == "hole_grid":
            gx, gy, gw, gh, pad = hole_grid_bounds(p)
            cols, rows, pitch = int(p["cols"]), int(p["rows"]), float(p["pitch"])
            border_only = bool(p.get("border_only", True))
            ffill = p.get("frame_fill", "#c9d2d8")
            fstroke = p.get("frame_stroke", MUTED)
            lines.append(f'<rect x="{gx}" y="{gy}" width="{gw}" height="{gh}" rx="3" ry="3" fill="{ffill}" stroke="{fstroke}"/>')
            if border_only and cols > 2 and rows > 2:
                ix, iy = gx + pad + pitch * 0.9, gy + pad + pitch * 0.9
                iw, ih = (cols - 2) * pitch + pitch * 0.2, (rows - 2) * pitch + pitch * 0.2
                lines.append(f'<rect x="{ix:.1f}" y="{iy:.1f}" width="{iw:.1f}" height="{ih:.1f}" fill="#ffffff" stroke="{fstroke}"/>')
            hl_map = {(h["col"], h["row"]): h for h in p.get("highlights", [])}
            hr = pitch * 0.28
            for r in range(rows):
                for c in range(cols):
                    if border_only and 0 < c < cols - 1 and 0 < r < rows - 1:
                        continue
                    cx = gx + pad + (c + 0.5) * pitch
                    cy = gy + pad + (rows - 1 - r + 0.5) * pitch
                    hl = hl_map.get((c, r))
                    hfill = hl.get("fill", ORANGE) if hl else "#ffffff"
                    hstroke = hl.get("stroke", INK) if hl else MUTED
                    lines.append(f'<circle cx="{cx:.1f}" cy="{cy:.1f}" r="{hr:.1f}" fill="{hfill}" stroke="{hstroke}" stroke-width="0.9"/>')
            for idx, lbl in enumerate(p.get("x_labels", [])):
                lx = gx + pad + (idx + 0.5) * pitch
                lines.append(f'<text x="{lx:.1f}" y="{gy + gh + 9:.1f}" text-anchor="middle" font-family="sans-serif" font-size="6.5" fill="{MUTED}">{escape(str(lbl))}</text>')
            for idx, lbl in enumerate(p.get("y_labels", [])):
                ly = gy + pad + (rows - 1 - idx + 0.5) * pitch + 2
                lines.append(f'<text x="{gx - 6:.1f}" y="{ly:.1f}" text-anchor="end" font-family="sans-serif" font-size="6.5" fill="{MUTED}">{escape(str(lbl))}</text>')
        elif kind == "image":
            href = escape(p["src"])
            if base_folder is not None and repo_root is not None:
                asset = resolve_asset_path(p["src"], base_folder, repo_root)
                data, _, _ = load_cropped_image_bytes(asset, p.get("crop"))
                href = "data:image/png;base64," + base64.b64encode(data).decode("ascii")
            lines.append(
                f'<image x="{p["x"]}" y="{p["y"]}" width="{p["width"]}" height="{p["height"]}" '
                f'preserveAspectRatio="xMidYMid meet" href="{href}"/>'
            )
        else:
            lines.append(
                f'<text x="{p["x"]}" y="{p["y"]}" font-family="sans-serif" font-size="{p.get("size", 10)}" fill="{p.get("fill", INK)}">{escape(p["text"])}</text>'
            )
    return "\n".join(lines + ["</svg>", ""])


class Diagram(Flowable):
    def __init__(self, diagram, font, scale=1.0, base_folder: Path | None = None, repo_root: Path | None = None):
        super().__init__()
        self.diagram, self.font, self.scale = diagram, font, scale
        self.base_folder, self.repo_root = base_folder, repo_root
        self.width = diagram["width"] * scale
        self.height = diagram["height"] * scale

    def draw(self):
        c = self.canv
        c.saveState()
        c.scale(self.scale, self.scale)
        h = self.diagram["height"]
        for p in self.diagram["primitives"]:
            stroke_hex = p.get("stroke", INK)
            fill_hex = p.get("fill", "#ffffff")
            c.setStrokeColor(colors.HexColor(stroke_hex))
            c.setFillColor(colors.HexColor(fill_hex))
            c.setLineWidth(p.get("stroke_width", p.get("width", 1)))
            kind = p["type"]
            if kind == "rect":
                c.rect(p["x"], h - p["y"] - p["height"], p["width"], p["height"], fill=1)
            elif kind == "roundrect":
                c.roundRect(p["x"], h - p["y"] - p["height"], p["width"], p["height"], p.get("rx", 6), fill=1, stroke=1)
            elif kind == "circle":
                c.circle(p["cx"], h - p["cy"], p["r"], fill=1)
            elif kind == "ellipse":
                cx, cy, rx, ry = p["cx"], h - p["cy"], p["rx"], p["ry"]
                c.ellipse(cx - rx, cy - ry, cx + rx, cy + ry, fill=1, stroke=1)
            elif kind == "line":
                c.line(p["x1"], h - p["y1"], p["x2"], h - p["y2"])
                if p.get("arrow"):
                    self._draw_arrow(c, arrow_points(p), h, stroke_hex)
            elif kind == "polygon":
                pts = p["points"]
                shape = c.beginPath()
                shape.moveTo(pts[0][0], h - pts[0][1])
                for px, py in pts[1:]:
                    shape.lineTo(px, h - py)
                shape.close()
                c.drawPath(shape, fill=1, stroke=1)
            elif kind == "polyline":
                pts = p["points"]
                c.setLineJoin(1)
                c.setLineCap(1)
                shape = c.beginPath()
                shape.moveTo(pts[0][0], h - pts[0][1])
                for px, py in pts[1:]:
                    shape.lineTo(px, h - py)
                c.drawPath(shape, fill=0, stroke=1)
                if p.get("arrow"):
                    apts = arrow_points({"x1": pts[-2][0], "y1": pts[-2][1], "x2": pts[-1][0], "y2": pts[-1][1]})
                    self._draw_arrow(c, apts, h, stroke_hex)
            elif kind == "badge":
                label = p["text"]
                size = p.get("size", 8)
                px = p.get("padding_x", 6)
                py = p.get("padding_y", 3)
                bw = pdfmetrics.stringWidth(label, self.font, size) + 2 * px
                bh = size + 2 * py
                c.setFillColor(colors.HexColor(p.get("fill", ACCENT)))
                c.roundRect(p["x"], h - p["y"] - bh, bw, bh, bh / 2, fill=1, stroke=0)
                c.setFillColor(colors.HexColor(p.get("text_color", "#ffffff")))
                c.setFont(self.font, size)
                c.drawString(p["x"] + px, h - p["y"] - py - size * 0.85, label)
            elif kind == "hole_grid":
                gx, gy, gw, gh, pad = hole_grid_bounds(p)
                cols, rows, pitch = int(p["cols"]), int(p["rows"]), float(p["pitch"])
                border_only = bool(p.get("border_only", True))
                c.setFillColor(colors.HexColor(p.get("frame_fill", "#c9d2d8")))
                c.setStrokeColor(colors.HexColor(p.get("frame_stroke", MUTED)))
                c.setLineWidth(1)
                c.roundRect(gx, h - gy - gh, gw, gh, 3, fill=1, stroke=1)
                if border_only and cols > 2 and rows > 2:
                    ix, iy = gx + pad + pitch * 0.9, gy + pad + pitch * 0.9
                    iw, ih = (cols - 2) * pitch + pitch * 0.2, (rows - 2) * pitch + pitch * 0.2
                    c.setFillColor(colors.white)
                    c.rect(ix, h - iy - ih, iw, ih, fill=1, stroke=1)
                hl_map = {(item["col"], item["row"]): item for item in p.get("highlights", [])}
                hr = pitch * 0.28
                for r in range(rows):
                    for col_i in range(cols):
                        if border_only and 0 < col_i < cols - 1 and 0 < r < rows - 1:
                            continue
                        cx = gx + pad + (col_i + 0.5) * pitch
                        cy = gy + pad + (rows - 1 - r + 0.5) * pitch
                        hl = hl_map.get((col_i, r))
                        c.setFillColor(colors.HexColor(hl.get("fill", ORANGE) if hl else "#ffffff"))
                        c.setStrokeColor(colors.HexColor(hl.get("stroke", INK) if hl else MUTED))
                        c.setLineWidth(0.9)
                        c.circle(cx, h - cy, hr, fill=1, stroke=1)
                c.setFillColor(colors.HexColor(MUTED))
                c.setFont(self.font, 6.5)
                for idx, lbl in enumerate(p.get("x_labels", [])):
                    lx = gx + pad + (idx + 0.5) * pitch
                    c.drawCentredString(lx, h - (gy + gh + 9), str(lbl))
                for idx, lbl in enumerate(p.get("y_labels", [])):
                    ly = gy + pad + (rows - 1 - idx + 0.5) * pitch + 2
                    c.drawRightString(gx - 6, h - ly, str(lbl))
            elif kind == "image":
                if self.base_folder is not None and self.repo_root is not None:
                    asset = resolve_asset_path(p["src"], self.base_folder, self.repo_root)
                    data, _, _ = load_cropped_image_bytes(asset, p.get("crop"))
                    reader = ImageReader(io.BytesIO(data))
                    c.drawImage(
                        reader, p["x"], h - p["y"] - p["height"],
                        width=p["width"], height=p["height"],
                        preserveAspectRatio=True, mask="auto",
                    )
            else:
                c.setFont(self.font, p.get("size", 10))
                c.setFillColor(colors.HexColor(p.get("fill", INK)))
                c.drawString(p["x"], h - p["y"], p["text"])
        c.restoreState()

    @staticmethod
    def _draw_arrow(c, pts, h, stroke_hex):
        shape = c.beginPath()
        shape.moveTo(pts[0][0], h - pts[0][1])
        for ax, ay in pts[1:]:
            shape.lineTo(ax, h - ay)
        shape.close()
        c.setFillColor(colors.HexColor(stroke_hex))
        c.drawPath(shape, fill=1, stroke=0)


class RoundedCard(Flowable):
    def __init__(self, inner_flowables, width=CONTENT_WIDTH, bg=CARD_BG, border=CARD_BORDER, pad=10, radius=8):
        super().__init__()
        self.inner = inner_flowables
        self.width = width
        self.bg = bg
        self.border = border
        self.pad = pad
        self.radius = radius
        self._inner_heights = []
        self.height = 0

    def wrap(self, availWidth, availHeight):
        w = min(self.width, availWidth)
        self.width = w
        inner_w = max(1, w - 2 * self.pad)
        self._inner_heights = []
        total = 0
        for f in self.inner:
            _, fh = f.wrap(inner_w, availHeight)
            self._inner_heights.append(fh)
            total += fh
        self.height = total + 2 * self.pad
        return self.width, self.height

    def draw(self):
        c = self.canv
        c.saveState()
        c.setFillColor(colors.HexColor(self.bg))
        c.setStrokeColor(colors.HexColor(self.border))
        c.setLineWidth(0.8)
        c.roundRect(0, 0, self.width, self.height, self.radius, fill=1, stroke=1)
        y = self.height - self.pad
        for f, fh in zip(self.inner, self._inner_heights):
            y -= fh
            f.drawOn(c, self.pad, y)
        c.restoreState()


class StepHeader(Flowable):
    def __init__(self, index: int, title: str, font_bold: str, width=CONTENT_WIDTH):
        super().__init__()
        self.index = index
        self.title = title
        self.font_bold = font_bold
        self.width = width
        self.height = 28

    def wrap(self, availWidth, availHeight):
        self.width = min(self.width, availWidth)
        return self.width, self.height

    def draw(self):
        c = self.canv
        c.saveState()
        c.setFillColor(colors.HexColor(ACCENT))
        c.roundRect(0, 2, 34, 24, 5, fill=1, stroke=0)
        c.setFillColor(colors.white)
        c.setFont(self.font_bold, 13)
        c.drawCentredString(17, 9, f"{self.index:02d}")
        c.setFillColor(colors.HexColor(INK))
        c.setFont(self.font_bold, 16)
        c.drawString(44, 8, self.title)
        c.restoreState()


class NumberedInstruction(Flowable):
    def __init__(self, index: int, body_text: str, normal: str, bold: str, width=CONTENT_WIDTH):
        super().__init__()
        self.index = index
        self.normal = normal
        self.width = width
        style = ParagraphStyle(
            "NumStep", fontName=normal, fontSize=9.5, leading=14, textColor=colors.HexColor(INK)
        )
        self.para = Paragraph(escape(body_text).replace("\n", "<br/>"), style)
        self.height = 20

    def wrap(self, availWidth, availHeight):
        self.width = min(self.width, availWidth)
        _, ph = self.para.wrap(self.width - 24, availHeight)
        self.height = max(ph, 16) + 4
        return self.width, self.height

    def draw(self):
        c = self.canv
        c.saveState()
        cy = self.height - 9
        c.setFillColor(colors.HexColor(ACCENT))
        c.circle(8, cy, 7.5, fill=1, stroke=0)
        c.setFillColor(colors.white)
        c.setFont(self.normal, 8)
        c.drawCentredString(8, cy - 2.8, str(self.index))
        self.para.drawOn(c, 22, self.height - self.para.height - 1)
        c.restoreState()


class AxleRuler(Flowable):
    """True-scale 1:1 A4 axle reference ruler (1L = 8 mm)."""

    def __init__(self, items: list[dict], normal: str, bold: str, width=CONTENT_WIDTH):
        super().__init__()
        self.items = items
        self.normal = normal
        self.bold = bold
        self.width = width
        self.height = 28 + len(items) * 34

    def wrap(self, availWidth, availHeight):
        self.width = min(self.width, availWidth)
        return self.width, self.height

    def draw(self):
        c = self.canv
        c.saveState()
        c.setFillColor(colors.HexColor(CARD_BG))
        c.setStrokeColor(colors.HexColor(CARD_BORDER))
        c.roundRect(0, 0, self.width, self.height, 8, fill=1, stroke=1)
        c.setFillColor(colors.HexColor(ACCENT))
        c.setFont(self.bold, 8)
        c.drawString(12, self.height - 15, "TRUE-SCALE 1:1 AXLE RULER (1L = 8 mm - PRINT AT 100%)")
        y = self.height - 34
        for item in self.items:
            length_l = int(item["length_l"])
            label = item.get("label", f"{item.get('code', '')}  {length_l}L = {length_l * 8} mm")
            if item.get("quantity"):
                label += f"  x{item['quantity']}"
            bar_w = min(length_l * STUD_PT, self.width - 28)
            c.setFillColor(colors.HexColor(INK))
            c.setFont(self.bold, 8.5)
            c.drawString(14, y + 6, label)
            c.setFillColor(colors.HexColor(INK))
            c.rect(14, y - 3, bar_w, 4.5, fill=1, stroke=0)
            c.setStrokeColor(colors.HexColor(MUTED))
            c.setLineWidth(0.5)
            tick_y = y - 10
            c.line(14, tick_y, 14 + bar_w, tick_y)
            for i in range(length_l + 1):
                tx = 14 + i * STUD_PT
                if tx <= 14 + bar_w + 0.5:
                    c.line(tx, tick_y - 2.5, tx, tick_y + 2.5)
            c.setFillColor(colors.HexColor(MUTED))
            c.setFont(self.normal, 6.5)
            c.drawRightString(14 + bar_w, tick_y - 8, f"{length_l * 8} mm")
            y -= 34
        c.restoreState()


class AxleSequence(Flowable):
    """Directional 1 -> N exploded shaft stacking sequence strip."""

    def __init__(self, spec: dict, normal: str, bold: str, width=CONTENT_WIDTH):
        super().__init__()
        self.spec = spec
        self.normal = normal
        self.bold = bold
        self.width = width
        self.height = 68

    def wrap(self, availWidth, availHeight):
        self.width = min(self.width, availWidth)
        return self.width, self.height

    def draw(self):
        c = self.canv
        c.saveState()
        from_lbl = self.spec.get("from_label", "INSIDE")
        to_lbl = self.spec.get("to_label", "OUTSIDE")
        items = self.spec.get("items", [])
        c.setFillColor(colors.HexColor(INK))
        c.setFont(self.bold, 7.5)
        c.drawString(0, self.height - 10, from_lbl)
        c.drawRightString(self.width, self.height - 10, to_lbl)
        lw_from = pdfmetrics.stringWidth(from_lbl, self.bold, 7.5) + 10
        lw_to = pdfmetrics.stringWidth(to_lbl, self.bold, 7.5) + 10
        c.setStrokeColor(colors.HexColor(ACCENT))
        c.setLineWidth(1.2)
        c.line(lw_from, self.height - 7.5, self.width - lw_to, self.height - 7.5)
        c.setFillColor(colors.HexColor(ACCENT))
        end_x = self.width - lw_to
        tri = c.beginPath()
        tri.moveTo(end_x, self.height - 7.5)
        tri.lineTo(end_x - 6, self.height - 4.5)
        tri.lineTo(end_x - 6, self.height - 10.5)
        tri.close()
        c.drawPath(tri, fill=1, stroke=0)

        n = max(len(items), 1)
        gap = 5
        card_w = (self.width - gap * (n - 1)) / n
        card_h = 46
        for i, item in enumerate(items):
            x = i * (card_w + gap)
            c.setFillColor(colors.HexColor(CARD_BG))
            c.setStrokeColor(colors.HexColor(CARD_BORDER))
            c.setLineWidth(0.7)
            c.roundRect(x, 2, card_w, card_h, 5, fill=1, stroke=1)
            c.setFillColor(colors.HexColor(ACCENT))
            c.setFont(self.bold, 7.5)
            c.drawCentredString(x + card_w / 2, 37, str(item.get("index", i + 1)))
            c.setFillColor(colors.HexColor(INK))
            c.setFont(self.bold, 8.5)
            c.drawCentredString(x + card_w / 2, 22, str(item["code"]))
            c.setFillColor(colors.HexColor(MUTED))
            c.setFont(self.normal, 6.5)
            c.drawCentredString(x + card_w / 2, 9, str(item.get("role", "")))
        c.restoreState()


class PartCard(Flowable):
    def __init__(self, code: str, qty: int, title: str, note: str, normal: str, bold: str,
                 img_bytes: bytes | None = None, width=164, height=96):
        super().__init__()
        self.code = code
        self.qty = qty
        self.title = title
        self.note = note
        self.normal = normal
        self.bold = bold
        self.img_bytes = img_bytes
        self.width = width
        self.height = height

    def draw(self):
        c = self.canv
        c.saveState()
        c.setFillColor(colors.white)
        c.setStrokeColor(colors.HexColor(CARD_BORDER))
        c.setLineWidth(0.8)
        c.roundRect(0, 0, self.width, self.height, 7, fill=1, stroke=1)
        # Code badge
        bw = max(24, pdfmetrics.stringWidth(self.code, self.bold, 7.5) + 10)
        c.setFillColor(colors.HexColor(ACCENT))
        c.roundRect(7, self.height - 19, bw, 13, 3, fill=1, stroke=0)
        c.setFillColor(colors.white)
        c.setFont(self.bold, 7.5)
        c.drawCentredString(7 + bw / 2, self.height - 15.2, self.code)
        # Quantity
        c.setFillColor(colors.HexColor(INK))
        c.setFont(self.bold, 9)
        c.drawRightString(self.width - 7, self.height - 15.5, f"x{self.qty}")
        # Optional thumbnail
        if self.img_bytes is not None:
            reader = ImageReader(io.BytesIO(self.img_bytes))
            img_h = max(24, self.height - 48)
            c.drawImage(reader, 8, 28, width=self.width - 16, height=img_h,
                        preserveAspectRatio=True, anchor="c", mask="auto")
            title_y = 18
        else:
            title_y = self.height / 2 - 2
        c.setFillColor(colors.HexColor(INK))
        c.setFont(self.bold, 8)
        c.drawString(8, title_y, self.title[:30])
        if self.note:
            c.setFillColor(colors.HexColor(MUTED))
            c.setFont(self.normal, 6.8)
            c.drawString(8, 7, self.note[:38])
        c.restoreState()


def make_numbered_canvas(normal: str, kicker: str, footer_left: str):
    class NumberedCanvas(pdfcanvas.Canvas):
        def __init__(self, *args, **kwargs):
            super().__init__(*args, **kwargs)
            self._saved_page_states = []

        def showPage(self):
            self._saved_page_states.append(dict(self.__dict__))
            self._startPage()

        def save(self):
            total = len(self._saved_page_states)
            for state in self._saved_page_states:
                self.__dict__.update(state)
                self._draw_chrome(total)
                super().showPage()
            super().save()

        def _draw_chrome(self, total: int):
            self.saveState()
            # Top teal accent bar
            self.setFillColor(colors.HexColor(ACCENT))
            self.rect(0, A4[1] - 5, A4[0], 5, fill=1, stroke=0)
            if kicker:
                self.setFont(normal, 7.5)
                self.setFillColor(colors.HexColor(ACCENT))
                self.drawString(42, A4[1] - 24, kicker.upper())
            # Footer
            self.setStrokeColor(colors.HexColor("#cdd9df"))
            self.setLineWidth(0.7)
            self.line(42, 37, A4[0] - 42, 37)
            self.setFont(normal, 8)
            self.setFillColor(colors.HexColor(MUTED))
            self.drawString(42, 24, footer_left)
            self.drawRightString(A4[0] - 42, 24, f"{self._pageNumber:02d} / {total:02d}")
            self.restoreState()

    return NumberedCanvas


def fonts(regular=None, bold=None):
    if bool(regular) != bool(bold):
        raise ValueError("Supply both --font and --bold-font")
    if regular:
        pdfmetrics.registerFont(TTFont("Guide", str(regular)))
        pdfmetrics.registerFont(TTFont("Guide-Bold", str(bold)))
        pdfmetrics.registerFontFamily(
            "Guide", normal="Guide", bold="Guide-Bold", italic="Guide", boldItalic="Guide-Bold"
        )
        return "Guide", "Guide-Bold"
    return "Helvetica", "Helvetica-Bold"


def validate_text_coverage(values, font):
    font_obj = pdfmetrics.getFont(font)
    for value in values:
        for ch in str(value):
            if ch in "\n\r\t":
                continue
            if font.startswith("Helvetica"):
                if ord(ch) > 127:
                    raise ValueError("Non-ASCII text requires --font and --bold-font covering all characters")
            elif ord(ch) not in font_obj.face.charToGlyph:
                raise ValueError("Font does not cover character " + repr(ch))


def _load_step_diagram(folder: Path, rel_str: str, font: str, repo_root: Path):
    relative = Path(text(rel_str, "Step diagram"))
    target = (folder / relative).resolve()
    if relative.is_absolute() or not target.is_relative_to(folder) or target.suffix != ".json":
        raise ValueError("Step diagrams must be JSON files inside the design folder")
    diagram = validate_diagram(load(target), font, base_folder=folder, repo_root=repo_root)
    return relative.as_posix(), diagram


def prepare(folder, font, inventory_path: Path | None = None, skip_inventory_check: bool = False):
    folder = Path(folder).resolve()
    guide, parts = load(folder / "guide.json"), load(folder / "parts.json")
    if parts.get("schema_version") != 1 or not parts.get("requirements"):
        raise ValueError("parts.json requires schema_version 1 and requirements")

    inv_file = None if skip_inventory_check else find_inventory(folder, inventory_path)
    if inv_file is not None:
        check_inventory_compliance(parts, inv_file)
    repo_root = find_repo_root(folder, inv_file)

    required, labels = Counter(), {}
    for row in parts["requirements"]:
        code = text(row["code"], "Part code")
        if code in labels:
            raise ValueError("Duplicate part code: " + code)
        labels[code] = text(row["description"], "Part description")
        required[code] = count(row["quantity"])
    for key in ("title", "status", "introduction"):
        text(guide.get(key), key)
    if not isinstance(guide.get("verification_notes"), list) or not guide["verification_notes"]:
        raise ValueError("guide.json needs verification_notes")
    for note in guide["verification_notes"]:
        text(note, "Verification note")
    if not isinstance(guide.get("steps"), list) or not guide["steps"]:
        raise ValueError("guide.json needs assembly steps")

    added, diagrams, all_text = Counter(), {}, list(labels.values())
    all_text += [guide["title"], guide.get("subtitle", ""), guide["status"], guide["introduction"]]
    all_text += guide["verification_notes"] + list(labels)
    for opt_key in ("kicker", "footer_left", "workflow_steps", "hero_badge", "hero_caption",
                    "how_to_read", "before_starting", "disclaimer"):
        if guide.get(opt_key):
            all_text.append(str(guide[opt_key]))

    if guide.get("hero_diagram"):
        rel, diag = _load_step_diagram(folder, guide["hero_diagram"], font, repo_root)
        diagrams[rel] = diag
        all_text += [p["text"] for p in diag["primitives"] if p["type"] in ("text", "badge")]

    for grp in guide.get("part_groups", []):
        all_text += [text(grp.get("title"), "Part group title")]
        if grp.get("subtitle"):
            all_text.append(grp["subtitle"])
        for c_code in grp.get("codes", []):
            if c_code not in required:
                raise ValueError("Unknown part_group code: " + str(c_code))

    for step in guide["steps"]:
        all_text.append(text(step.get("title"), "Step title"))
        all_text.append(text(step.get("check"), "Step check"))
        has_single = isinstance(step.get("instruction"), str) and step["instruction"].strip()
        has_multi = isinstance(step.get("instructions"), list) and len(step["instructions"]) > 0
        if not has_single and not has_multi:
            raise ValueError("Step requires instruction or non-empty instructions")
        if has_single:
            all_text.append(step["instruction"])
        if has_multi:
            for item in step["instructions"]:
                all_text.append(text(item, "Step instruction item"))
        if step.get("summary"):
            all_text.append(step["summary"])
        if step.get("callout"):
            all_text.append(step["callout"])
        if not isinstance(step.get("parts"), list):
            raise ValueError("Step needs parts array (empty for adjustment-only steps)")
        for row in step["parts"]:
            if row["code"] not in required:
                raise ValueError("Unknown step part code: " + row["code"])
            added[row["code"]] += count(row["quantity"])

        if step.get("diagrams"):
            if not isinstance(step["diagrams"], list):
                raise ValueError("Step diagrams must be an array")
            for panel in step["diagrams"]:
                rel, diag = _load_step_diagram(folder, panel["diagram"], font, repo_root)
                diagrams[rel] = diag
                all_text += [p["text"] for p in diag["primitives"] if p["type"] in ("text", "badge")]
                if panel.get("caption"):
                    all_text.append(panel["caption"])
        elif step.get("diagram"):
            rel, diag = _load_step_diagram(folder, step["diagram"], font, repo_root)
            diagrams[rel] = diag
            all_text += [p["text"] for p in diag["primitives"] if p["type"] in ("text", "badge")]
        else:
            raise ValueError("Step needs diagram or diagrams")

    if added != required:
        raise ValueError(
            "Assembly additions must exactly match required parts: "
            + json.dumps({"required": dict(required), "added": dict(added)})
        )
    validate_text_coverage(all_text, font)
    return guide, parts, diagrams


def _build_part_visual_bytes(guide: dict, folder: Path, repo_root: Path) -> dict[str, bytes]:
    cache: dict[str, bytes] = {}
    for code, spec in guide.get("part_visuals", {}).items():
        if isinstance(spec, dict) and spec.get("src"):
            asset = resolve_asset_path(spec["src"], folder, repo_root)
            raw, _, _ = load_cropped_image_bytes(asset, spec.get("crop"))
            cache[code] = raw
    return cache


def _card_grid(cards: list[Flowable], cols: int, gap: float = 8.0):
    if not cards:
        return None
    rows = []
    for i in range(0, len(cards), cols):
        row = cards[i : i + cols]
        while len(row) < cols:
            row.append("")
        rows.append(row)
    col_w = (CONTENT_WIDTH - gap * (cols - 1)) / cols
    tbl = Table(rows, colWidths=[col_w] * cols, hAlign="LEFT")
    tbl.setStyle(TableStyle([
        ("VALIGN", (0, 0), (-1, -1), "TOP"),
        ("LEFTPADDING", (0, 0), (-1, -1), 0),
        ("RIGHTPADDING", (0, 0), (-1, -1), gap),
        ("TOPPADDING", (0, 0), (-1, -1), 0),
        ("BOTTOMPADDING", (0, 0), (-1, -1), gap),
    ]))
    return tbl


def render(folder, regular=None, bold=None, inventory_path: Path | None = None,
           skip_inventory_check: bool = False, render_pngs: Path | None = None):
    folder = Path(folder).resolve()
    normal, heavy = fonts(regular, bold)
    guide, parts, diagrams = prepare(folder, normal, inventory_path=inventory_path, skip_inventory_check=skip_inventory_check)
    inv_file = None if skip_inventory_check else find_inventory(folder, inventory_path)
    repo_root = find_repo_root(folder, inv_file)
    visuals = _build_part_visual_bytes(guide, folder, repo_root)
    req_by_code = {r["code"]: r for r in parts["requirements"]}

    heavy_texts = [guide["title"]] + [s["title"] for s in guide["steps"]]
    validate_text_coverage(heavy_texts, heavy)

    styles = getSampleStyleSheet()
    styles.add(ParagraphStyle("GuideBody", fontName=normal, fontSize=9.5, leading=14, textColor=colors.HexColor(INK), spaceAfter=6))
    styles.add(ParagraphStyle("GuideTitle", fontName=heavy, fontSize=24, leading=29, textColor=colors.HexColor(INK), spaceAfter=10))
    styles.add(ParagraphStyle("GuideHeading", fontName=heavy, fontSize=14, leading=19, textColor=colors.HexColor(ACCENT), spaceAfter=8))
    styles.add(ParagraphStyle("GuideSubhead", fontName=heavy, fontSize=9, leading=12, textColor=colors.HexColor(ACCENT), spaceAfter=4))
    styles.add(ParagraphStyle("GuideSmall", fontName=normal, fontSize=8, leading=11.5, textColor=colors.HexColor(MUTED), spaceAfter=4))
    styles.add(ParagraphStyle("GuideHeaderWhite", fontName=heavy, fontSize=8, leading=11, textColor=colors.white))
    styles.add(ParagraphStyle("GuideAmber", fontName=normal, fontSize=8.5, leading=13, textColor=colors.HexColor(AMBER_INK)))
    styles.add(ParagraphStyle("GuideWorkflow", fontName=heavy, fontSize=9, leading=12, textColor=colors.HexColor(ACCENT), spaceAfter=10))
    body, small, amber = styles["GuideBody"], styles["GuideSmall"], styles["GuideAmber"]

    def p(value, style=body):
        return Paragraph(escape(str(value)).replace("\n", "<br/>"), style)

    # --- COVER PAGE ---
    story = [p(guide["title"], styles["GuideTitle"])]
    if guide.get("subtitle"):
        story.append(p(guide["subtitle"]))
    if guide.get("workflow_steps"):
        story.append(p(guide["workflow_steps"], styles["GuideWorkflow"]))
    if guide.get("hero_diagram"):
        hkey = Path(guide["hero_diagram"]).as_posix()
        hdiag = diagrams[hkey]
        scale = min(1.0, (CONTENT_WIDTH - 24) / hdiag["width"])
        hero_inner = []
        if guide.get("hero_badge"):
            hero_inner.append(p(guide["hero_badge"], styles["GuideSubhead"]))
        hero_inner.append(Diagram(hdiag, normal, scale=scale, base_folder=folder, repo_root=repo_root))
        if guide.get("hero_caption"):
            hero_inner.append(Spacer(1, 4))
            hero_inner.append(p(guide["hero_caption"], small))
        story += [RoundedCard(hero_inner, bg=CARD_BG, border=CARD_BORDER, pad=10), Spacer(1, 10)]

    if guide.get("summary_highlights"):
        sh = guide["summary_highlights"]
        story += [
            RoundedCard([p(sh.get("heading", ""), styles["GuideHeading"]), p(sh.get("text", ""), small)], bg=CARD_BG, border=CARD_BORDER, pad=10),
            Spacer(1, 8),
        ]

    story += [p("Status: " + guide["status"], styles["GuideHeading"]), p(guide["introduction"])]
    if guide.get("how_to_read"):
        story += [Spacer(1, 4), p(guide["how_to_read"], body)]

    callout_notes = guide.get("before_starting")
    if callout_notes:
        text_list = [callout_notes] if isinstance(callout_notes, str) else list(callout_notes)
        story += [Spacer(1, 6), RoundedCard([p("Before building: " + t, amber) for t in text_list], bg=AMBER_BG, border=AMBER_BORDER, pad=10)]
    else:
        story += [Spacer(1, 6), RoundedCard([p("Before building", styles["GuideSubhead"])] + [p(n, amber) for n in guide["verification_notes"]], bg=AMBER_BG, border=AMBER_BORDER, pad=10)]

    if guide.get("disclaimer"):
        story += [Spacer(1, 8), p(guide["disclaimer"], small)]

    # --- PARTS PAGES ---
    if guide.get("part_groups"):
        for grp in guide["part_groups"]:
            story.append(PageBreak())
            story.append(p(grp["title"], styles["GuideHeading"]))
            if grp.get("subtitle"):
                story.append(p(grp["subtitle"], small))
            cards = []
            cols = 3 if len(grp.get("codes", [])) <= 6 else 4
            card_w = (CONTENT_WIDTH - 8 * (cols - 1)) / cols
            for code in grp["codes"]:
                row = req_by_code[code]
                pv = guide.get("part_visuals", {}).get(code, {})
                cards.append(PartCard(
                    code=code, qty=row["quantity"],
                    title=pv.get("label", row["description"]),
                    note=pv.get("note", ""),
                    normal=normal, bold=heavy,
                    img_bytes=visuals.get(code),
                    width=card_w, height=102 if code in visuals else 64,
                ))
            grid = _card_grid(cards, cols=cols, gap=8)
            if grid:
                story += [Spacer(1, 6), grid]
            if grp.get("axle_ruler"):
                story += [Spacer(1, 8), AxleRuler(grp["axle_ruler"], normal, heavy)]
            if grp.get("note"):
                story += [Spacer(1, 8), RoundedCard([p(grp["note"], body)], bg=CARD_BG, border=CARD_BORDER, pad=9)]
            if grp.get("warning"):
                story += [Spacer(1, 8), RoundedCard([p(grp["warning"], amber)], bg=AMBER_BG, border=AMBER_BORDER, pad=9)]
    else:
        story += [Spacer(1, 10), p("Parts to prepare", styles["GuideHeading"])]
        rows = [[p("Code", styles["GuideHeaderWhite"]), p("Part", styles["GuideHeaderWhite"]), p("Count", styles["GuideHeaderWhite"])]]
        for row in parts["requirements"]:
            rows.append([p(row["code"], small), p(row["description"], small), p(row["quantity"], small)])
        table = LongTable(rows, colWidths=[55, CONTENT_WIDTH - 110, 55], repeatRows=1, hAlign="LEFT")
        table.setStyle(TableStyle([
            ("BACKGROUND", (0, 0), (-1, 0), colors.HexColor(INK)),
            ("ROWBACKGROUNDS", (0, 1), (-1, -1), [colors.white, colors.HexColor(CARD_BG)]),
            ("VALIGN", (0, 0), (-1, -1), "TOP"),
            ("TOPPADDING", (0, 0), (-1, -1), 6),
            ("BOTTOMPADDING", (0, 0), (-1, -1), 5),
        ]))
        story.append(table)

    # --- STEP PAGES ---
    use_visual_tray = bool(guide.get("part_visuals") or guide.get("part_groups"))
    for index, step in enumerate(guide["steps"], 1):
        story.append(PageBreak())
        story.append(StepHeader(index, step["title"], heavy))
        if step.get("summary"):
            story += [Spacer(1, 2), p(step["summary"], small)]

        if use_visual_tray and step["parts"]:
            story.append(p("PARTS ADDED IN THIS STEP", styles["GuideSubhead"]))
            cols = min(max(len(step["parts"]), 1), 6)
            card_w = min(115, (CONTENT_WIDTH - 6 * (cols - 1)) / cols)
            tray_cards = []
            for item in step["parts"]:
                code = item["code"]
                row = req_by_code[code]
                pv = guide.get("part_visuals", {}).get(code, {})
                tray_cards.append(PartCard(
                    code=code, qty=item["quantity"],
                    title=pv.get("label", row["description"]),
                    note="", normal=normal, bold=heavy,
                    img_bytes=visuals.get(code),
                    width=card_w, height=78 if code in visuals else 50,
                ))
            tray = _card_grid(tray_cards, cols=cols, gap=6)
            if tray:
                story += [tray, Spacer(1, 6)]
        else:
            addition = ", ".join(row["code"] + " x" + str(row["quantity"]) for row in step["parts"]) or "No new parts"
            story += [p("Add: " + addition, small), Spacer(1, 6)]

        if step.get("axle_sequence"):
            story += [AxleSequence(step["axle_sequence"], normal, heavy), Spacer(1, 8)]

        if step.get("diagrams"):
            panels = step["diagrams"]
            n_panels = len(panels)
            panel_gap = 8
            panel_w = (CONTENT_WIDTH - panel_gap * (n_panels - 1)) / n_panels
            panel_cells = []
            for panel in panels:
                pkey = Path(panel["diagram"]).as_posix()
                pdiag = diagrams[pkey]
                scale = min(1.0, (panel_w - 16) / pdiag["width"])
                inner = [Diagram(pdiag, normal, scale=scale, base_folder=folder, repo_root=repo_root)]
                if panel.get("caption"):
                    inner += [Spacer(1, 3), p(panel["caption"], small)]
                panel_cells.append(RoundedCard(inner, width=panel_w, bg=CARD_BG, border=CARD_BORDER, pad=8))
            ptbl = Table([panel_cells], colWidths=[panel_w] * n_panels, hAlign="LEFT")
            ptbl.setStyle(TableStyle([
                ("VALIGN", (0, 0), (-1, -1), "TOP"),
                ("LEFTPADDING", (0, 0), (-1, -1), 0),
                ("RIGHTPADDING", (0, 0), (-1, -1), panel_gap),
                ("TOPPADDING", (0, 0), (-1, -1), 0),
                ("BOTTOMPADDING", (0, 0), (-1, -1), 0),
            ]))
            story += [ptbl, Spacer(1, 10)]
        else:
            dkey = Path(step["diagram"]).as_posix()
            diag = diagrams[dkey]
            scale = min(1.0, (CONTENT_WIDTH - 16) / diag["width"])
            story += [
                RoundedCard([Diagram(diag, normal, scale=scale, base_folder=folder, repo_root=repo_root)], bg=CARD_BG, border=CARD_BORDER, pad=8),
                Spacer(1, 10),
            ]

        if step.get("callout"):
            story += [RoundedCard([p(step["callout"], body)], bg=ACCENT_SOFT, border=CARD_BORDER, pad=8), Spacer(1, 8)]

        if step.get("instructions"):
            for i_idx, line in enumerate(step["instructions"], 1):
                story += [NumberedInstruction(i_idx, line, normal, heavy), Spacer(1, 4)]
        else:
            story.append(p(step["instruction"]))

        if step.get("table"):
            tspec = step["table"]
            if tspec.get("title"):
                story += [Spacer(1, 6), p(tspec["title"], styles["GuideSubhead"])]
            trows = [[p(h, styles["GuideHeaderWhite"]) for h in tspec["headers"]]]
            for tr in tspec["rows"]:
                trows.append([p(cell, small) for cell in tr])
            ncols = max(len(tspec["headers"]), 1)
            tbl = LongTable(trows, colWidths=[CONTENT_WIDTH / ncols] * ncols, repeatRows=1, hAlign="LEFT")
            tbl.setStyle(TableStyle([
                ("BACKGROUND", (0, 0), (-1, 0), colors.HexColor(INK)),
                ("ROWBACKGROUNDS", (0, 1), (-1, -1), [colors.white, colors.HexColor(CARD_BG)]),
                ("VALIGN", (0, 0), (-1, -1), "TOP"),
                ("TOPPADDING", (0, 0), (-1, -1), 5),
                ("BOTTOMPADDING", (0, 0), (-1, -1), 4),
            ]))
            story += [Spacer(1, 4), tbl]

        story += [
            Spacer(1, 8),
            KeepTogether([
                RoundedCard([p("Check", styles["GuideSubhead"]), p(step["check"], amber)], bg=AMBER_BG, border=AMBER_BORDER, pad=9)
            ]),
        ]

    # --- FINAL SUMMARY PAGE ---
    if guide.get("final_summary"):
        fs = guide["final_summary"]
        story.append(PageBreak())
        story.append(p(fs.get("title", "Final check and parts summary"), styles["GuideHeading"]))
        if fs.get("subtitle"):
            story.append(p(fs["subtitle"], body))
        if fs.get("rows"):
            srows = [[p("Part / code", styles["GuideHeaderWhite"]), p("Total", styles["GuideHeaderWhite"]), p("Distribution", styles["GuideHeaderWhite"])]]
            for r in fs["rows"]:
                srows.append([p(r["part"], small), p(r["total"], small), p(r["distribution"], small)])
            stbl = LongTable(srows, colWidths=[150, 65, CONTENT_WIDTH - 215], repeatRows=1, hAlign="LEFT")
            stbl.setStyle(TableStyle([
                ("BACKGROUND", (0, 0), (-1, 0), colors.HexColor(INK)),
                ("ROWBACKGROUNDS", (0, 1), (-1, -1), [colors.white, colors.HexColor(CARD_BG)]),
                ("VALIGN", (0, 0), (-1, -1), "TOP"),
                ("TOPPADDING", (0, 0), (-1, -1), 5),
                ("BOTTOMPADDING", (0, 0), (-1, -1), 4),
            ]))
            story += [Spacer(1, 6), stbl]
        if fs.get("pre_run_check"):
            story += [Spacer(1, 10), RoundedCard([p("Before powering on", styles["GuideSubhead"]), p(fs["pre_run_check"], body)], bg=CARD_BG, border=CARD_BORDER, pad=10)]
        if fs.get("limitations"):
            story += [Spacer(1, 8), p(fs["limitations"], small)]
        if fs.get("references"):
            story += [Spacer(1, 8), p("Sources & references", styles["GuideSubhead"])]
            for ref in fs["references"]:
                story.append(p(ref, small))

    kicker = guide.get("kicker", "")
    footer_left = guide.get("footer_left", "Assembly guide - see verification notes")
    canvas_cls = make_numbered_canvas(normal, kicker, footer_left)

    output = folder / "build-guide.pdf"
    temp_pdf = folder / (".guide-" + uuid.uuid4().hex + ".tmp.pdf")
    try:
        doc = SimpleDocTemplate(
            str(temp_pdf), pagesize=A4, rightMargin=42, leftMargin=42,
            topMargin=42, bottomMargin=52, title=guide["title"], author="Brick Designs"
        )
        doc.build(story, canvasmaker=canvas_cls)
        for relative, diagram in diagrams.items():
            svg = diagram_svg(diagram, font=normal, base_folder=folder, repo_root=repo_root)
            (folder / relative).with_suffix(".svg").write_text(svg, encoding="utf-8")
        temp_pdf.replace(output)
    finally:
        temp_pdf.unlink(missing_ok=True)

    if render_pngs is not None:
        export_pdf_pngs(output, Path(render_pngs))

    return output


def export_pdf_pngs(pdf_path: Path, out_dir: Path, dpi: int = 130) -> list[Path]:
    try:
        import fitz
    except ImportError as exc:
        raise ValueError("PNG export requires PyMuPDF (pip install -r requirements-dev.txt)") from exc
    out_dir.mkdir(parents=True, exist_ok=True)
    saved = []
    with fitz.open(pdf_path) as doc:
        for i, page in enumerate(doc, 1):
            pix = page.get_pixmap(dpi=dpi)
            dest = out_dir / f"page-{i:02d}.png"
            pix.save(str(dest))
            saved.append(dest)
    return saved


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("design_folder", type=Path)
    parser.add_argument("--font", type=Path)
    parser.add_argument("--bold-font", type=Path)
    parser.add_argument("--inventory", type=Path)
    parser.add_argument("--skip-inventory-check", action="store_true")
    parser.add_argument("--render-pngs", type=Path)
    parser.add_argument("--validate-only", action="store_true")
    args = parser.parse_args()
    try:
        if args.validate_only:
            normal, _ = fonts(args.font, args.bold_font)
            prepare(
                args.design_folder, normal,
                inventory_path=args.inventory,
                skip_inventory_check=args.skip_inventory_check,
            )
            print("Guide source valid")
        else:
            print(render(
                args.design_folder, args.font, args.bold_font,
                inventory_path=args.inventory,
                skip_inventory_check=args.skip_inventory_check,
                render_pngs=args.render_pngs,
            ))
    except (ValueError, KeyError, TypeError, OSError) as exc:
        parser.exit(2, "Guide error: " + str(exc) + "\n")


if __name__ == "__main__":
    main()
