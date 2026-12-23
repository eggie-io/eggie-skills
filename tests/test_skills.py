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
_RANGE = re.compile(r"(\d+)\s+to\s+(\d+)\s+lines")
_BIG = re.compile(r"up\s+to\s+about\s+(\d+)")
_TRIM = re.compile(r"past\s+about\s+(\d+)\s+lines", re.I)


def test_agents_template_carries_its_own_size_ranges():
    # Every session loads a project's AGENTS.md whole, and once the file exists
    # no session reads eggie-rules again: lengths stated only in the skill never
    # reach the sessions that add to the file, and it grows without end.
    template = (_RULES / "assets" / "AGENTS.md").read_text()
    section = template.partition("## Keeping this file current\n")[2]
    assert section, "the template has no 'Keeping this file current' section"
    skill = (_RULES / "SKILL.md").read_text()
    in_file = set(_RANGE.findall(section))
    assert len(in_file) >= 2, f"the file's own and a folder's range: {sorted(in_file)}"
    assert in_file <= set(_RANGE.findall(skill)), f"template says {sorted(in_file)}"
    assert _BIG.findall(section), "no length for a big project"
    assert set(_BIG.findall(section)) == set(_BIG.findall(skill))


def test_agents_template_leaves_room_in_its_usual_range():
    # The template is where every project's file starts. Its hint comments are
    # deleted when it is filled; what is left must leave room for the project.
    template = (_RULES / "assets" / "AGENTS.md").read_text()
    section = template.partition("## Keeping this file current\n")[2]
    low = int(_RANGE.search(section).group(1))
    fixed = re.sub(r"<!--.*?-->\n?", "", template, flags=re.S).splitlines()
    assert len(fixed) >= 30, f"scanned {len(fixed)} lines of the template"
    assert len(fixed) <= low * 0.75, f"{len(fixed)} fixed lines, usual range starts at {low}"


def test_every_way_into_a_project_sends_a_long_file_to_be_trimmed():
    # A change reaches a project through setup, plan or a recipe; eggie-rules is
    # not read again once AGENTS.md exists. A check in one of them only leaves
    # the files that are already long untouched.
    limits = set(_TRIM.findall((_RULES / "SKILL.md").read_text()))
    assert len(limits) == 1, f"eggie-rules names {sorted(limits)}"
    # the length and where to go, in one sentence
    sent_on = re.compile(r"past\s+about\s+(\d+)\s+lines\s+\([^)]*\)\s+→\s+\*\*use\s+`eggie-rules`")
    for name in ("eggie-setup", "eggie-plan", "eggie-recipe"):
        text = (ROOT / name / "SKILL.md").read_text()
        assert set(sent_on.findall(text)) == limits, f"{name}: {sent_on.findall(text)}"


def test_imported_block_holds_the_sections_its_rules_point_at():
    # An imported project keeps its own AGENTS.md and gets only a block of ours.
    # The block's rules name other sections; one left out of the block means
    # the sentence that makes Codex open a folder's rules never reaches the file.
    template = (_RULES / "assets" / "AGENTS.md").read_text()
    keeping = template.partition("## Keeping this file current\n")[2]
    named = set(re.findall(r"(?<!\*)\*([A-Z][^*\n]+)\*(?!\*)", keeping))
    assert "Layout" in named, f"sections named by the rules: {sorted(named)}"
    skill = (_RULES / "SKILL.md").read_text()
    block, end, _ = skill.partition("holding only")[2].partition("The markers")
    assert block and end, "eggie-rules no longer lists what the imported block holds"
    for section in named:
        assert f"*{section}*" in block, f"the block leaves out {section}"


def test_agents_template_sends_agents_to_folder_rules():
    # Codex loads AGENTS.md only from the project root down to where it was
    # started, never from the folders below: a folder's own rules are read by
    # every agent only because the root file says to open them.
    template = (_RULES / "assets" / "AGENTS.md").read_text()
    layout = template.partition("## Layout\n")[2].partition("\n## ")[0]
    said = re.sub(r"<!--.*?-->\n?", "", layout, flags=re.S)
    assert said.strip(), "the template's Layout section has no text outside its hint"
    assert "`AGENTS.md`" in said and "read" in said, said
