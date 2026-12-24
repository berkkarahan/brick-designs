import * as fs from 'node:fs/promises';
import path from 'node:path';
import { fileURLToPath } from 'node:url';

const root = path.resolve(path.dirname(fileURLToPath(import.meta.url)), '..');
export const REQUIRED_SKILLS = [
  'design',
  'inventory',
  'explorer',
  'designer',
  'verifier',
  'documenter',
  'pdf-builder'
];
const ORCHESTRATOR_LINKS = [
  '../inventory/SKILL.md',
  '../explorer/SKILL.md',
  '../designer/SKILL.md',
  '../verifier/SKILL.md',
  '../documenter/SKILL.md',
  '../pdf-builder/SKILL.md'
];

export async function validateSkills(base = root) {
  const skillsRoot = path.join(base, '.agents', 'skills');
  const entries = await fs.readdir(skillsRoot, { withFileTypes: true });
  const discovered = entries.filter(e => e.isDirectory()).map(e => e.name).sort();
  for (const required of REQUIRED_SKILLS) {
    if (!discovered.includes(required)) {
      throw new Error('Missing required skill: ' + required);
    }
  }
  const results = [];
  for (const name of discovered) {
    const dir = path.join(skillsRoot, name);
    const file = path.join(dir, 'SKILL.md');
    const content = await fs.readFile(file, 'utf8');
    const front = content.match(/^---\r?\n([\s\S]*?)\r?\n---\r?\n/);
    if (!front) throw new Error(name + ': missing frontmatter');
    const declaredName = front[1].match(/^name:\s*([a-z0-9-]+)\s*$/m)?.[1];
    const encodedDescription = front[1].match(/^description:\s*("(?:\\.|[^"\\])*")\s*$/m)?.[1];
    if (declaredName !== name || !encodedDescription) throw new Error(name + ': invalid name/description');
    const description = JSON.parse(encodedDescription);
    if (!description.trim() || description.length > 1024 || !/use (when|for)/i.test(description))
      throw new Error(name + ': description must state use and stay within 1024 characters');
    if (content.split('\n').length > 500 || /TODO|FIXME|\[INSERT/i.test(content))
      throw new Error(name + ': unfinished or oversized skill');
    for (const match of content.matchAll(/\]\(([^)]+)\)/g)) {
      const raw = match[1].trim();
      if (/^https?:\/\//i.test(raw) || raw.startsWith('#')) continue;
      const target = path.resolve(dir, raw.split('#')[0]);
      await fs.access(target);
    }
    let refCount = 0;
    const refsDir = path.join(dir, 'references');
    let refs = [];
    try { refs = await fs.readdir(refsDir); }
    catch (e) { if (e.code !== 'ENOENT') throw e; }
    for (const ref of refs) {
      if (!content.includes('references/' + ref)) throw new Error(name + ': unlinked reference: ' + ref);
    }
    refCount = refs.length;
    if (name === 'design') {
      for (const link of ORCHESTRATOR_LINKS) {
        if (!content.includes('(' + link + ')')) {
          throw new Error('design orchestrator missing link to ' + link);
        }
      }
    }
    results.push({ name, description_characters: description.length, references: refCount });
  }
  return results;
}

if (typeof process !== 'undefined' && process.argv[1] && path.resolve(process.argv[1]) === fileURLToPath(import.meta.url)) {
  try { console.log(JSON.stringify(await validateSkills(), null, 2)); }
  catch (e) { console.error(e.message); process.exitCode = 1; }
}
