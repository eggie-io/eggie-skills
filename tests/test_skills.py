"""Every folder at the repository root is installed by `npx skills add` and
registered by its frontmatter name; the skills hand off to each other by
name. A mismatched name or a rename installs a skill nobody can call."""
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SKILLS = ROOT

_FRONTMATTER = re.compile(r"\A---\n(.*?)\n---\n", re.S)
_SKILL_REF = re.compile(r"\beggie-[a-z]+(?:-[a-z]+)*\b")
_LOCAL_FILE = re.compile(r"`((?:references|assets)/[^`]+)`")


def _skills() -> dict[str, Path]:
    found = {
        p.name: p / "SKILL.md"
        for p in SKILLS.iterdir()
        if p.is_dir() and (p / "SKILL.md").is_file()
    }
    assert len(found) >= 5, f"scanned {SKILLS}, found {sorted(found)}"
    return found


def _frontmatter(skill_md: Path) -> dict[str, str]:
    m = _FRONTMATTER.match(skill_md.read_text())
    assert m, f"{skill_md} has no frontmatter"
    fields = {}
    for line in m.group(1).splitlines():
        key, _, value = line.partition(":")
        fields[key.strip()] = value.strip()
    return fields


def test_frontmatter_name_matches_the_folder():
    for folder, skill_md in _skills().items():
        fm = _frontmatter(skill_md)
        assert fm.get("name") == folder, f"{skill_md}: name={fm.get('name')!r}"


def test_description_states_when_to_use_and_stays_short():
    for folder, skill_md in _skills().items():
        description = _frontmatter(skill_md).get("description", "")
        assert description.startswith("Use when"), f"{folder}: {description[:40]!r}"
        assert len(description) <= 500, f"{folder}: {len(description)} chars"


def test_every_skill_named_in_a_hand_off_exists():
    skills = _skills()
    for src in skills.values():
        for name in set(_SKILL_REF.findall(src.read_text())):
            assert name in skills, f"{src.relative_to(ROOT)} refers to {name}"


def test_every_bundled_file_a_skill_points_at_exists():
    for folder, skill_md in _skills().items():
        for rel in set(_LOCAL_FILE.findall(skill_md.read_text())):
            assert (skill_md.parent / rel).is_file(), f"{folder}: {rel}"


def test_audit_skill_names_no_stack():
    # The audit reads every project the same way; a stack named in its text
    # becomes the lens every other project gets judged through.
    recipes = (ROOT / "eggie-stack" / "references").glob("*.md")
    # "payload" is also an ordinary word in security guidance
    names = {part for r in recipes for part in r.stem.split("-")} - {"payload"}
    assert len(names) >= 8, sorted(names)
    files = list((ROOT / "eggie-audit").rglob("*.md"))
    assert files, "eggie-audit has no files"
    for path in files:
        text = path.read_text().lower()
        for name in names:
            assert not re.search(rf"\b{name}\b", text), f"{path.relative_to(ROOT)} names {name}"


_RULES = ROOT / "eggie-rules"
_LINE_LIMIT = re.compile(r"under (\d+) lines")


def test_agents_template_carries_its_own_size_limit():
    # Every session loads a project's AGENTS.md whole, and once the file exists
    # no session reads eggie-rules again: a limit stated only in the skill never
    # reaches the sessions that add to the file, and it grows without end.
    template = (_RULES / "assets" / "AGENTS.md").read_text()
    section = template.partition("## Keeping this file current\n")[2]
    assert section, "the template has no 'Keeping this file current' section"
    in_file = _LINE_LIMIT.findall(section)
    in_skill = _LINE_LIMIT.findall((_RULES / "SKILL.md").read_text())
    assert in_file and in_skill, f"limit missing: template {in_file}, skill {in_skill}"
    assert set(in_file) == set(in_skill), f"template says {in_file}, skill says {in_skill}"


def test_agents_template_leaves_room_under_its_limit():
    # The template is where every project's file starts. Its hint comments are
    # deleted when it is filled; what is left must leave room for the project.
    template = (_RULES / "assets" / "AGENTS.md").read_text()
    limit = int(_LINE_LIMIT.search(template).group(1))
    fixed = re.sub(r"<!--.*?-->\n?", "", template, flags=re.S).splitlines()
    assert len(fixed) >= 30, f"scanned {len(fixed)} lines of the template"
    assert len(fixed) <= limit * 0.65, f"{len(fixed)} fixed lines of a {limit}-line limit"


def test_agents_template_sends_agents_to_folder_rules():
    # Codex loads AGENTS.md only from the project root down to where it was
    # started, never from the folders below: a folder's own rules are read by
    # every agent only because the root file says to open them.
    template = (_RULES / "assets" / "AGENTS.md").read_text()
    layout = template.partition("## Layout\n")[2].partition("\n## ")[0]
    said = re.sub(r"<!--.*?-->\n?", "", layout, flags=re.S)
    assert said.strip(), "the template's Layout section has no text outside its hint"
    assert "`AGENTS.md`" in said and "read" in said, said
