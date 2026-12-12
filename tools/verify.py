"""Check release layouts, source parity, internal links and sensitive patterns."""
import json
from pathlib import Path
import re
from zipfile import ZipFile

from build_packages import ROOT, NAME, GUIDES, SETUP, SKILL, SKILL_FILES

PATTERN = re.compile(
    rb"[/]Users[/]|00[-]Master-Toolkit|03[-]Clients|Website[-]Consultancy-Public/|imms\.org\.uk|BEGIN [A-Z ]*PRIVATE KEY|"
    rb"gh[pousr]_[A-Za-z0-9]{30,}|github_pat_[A-Za-z0-9_]{35,}|"
    rb"AKIA[A-Z0-9]{16}|sk-[A-Za-z0-9_-]{24,}", re.I
)


def scan(data, name):
    assert not PATTERN.search(data), name


def links(path):
    for target in re.findall(r"\]\(([^)#]+)(?:#[^)]*)?\)", path.read_text()):
        if "://" not in target:
            assert (path.parent / target).exists(), (path, target)


def verify():
    for path in ROOT.rglob("*"):
        if path.is_file() and not {".git", "__pycache__"}.intersection(path.parts) and path.suffix != ".zip":
            scan(path.read_bytes(), path)
            if path.suffix == ".md":
                links(path)
    assert {p.name for p in SKILL.iterdir() if not p.name.startswith(".")} == set(SKILL_FILES)
    skill = (SKILL / "SKILL.md").read_text()
    header = skill.split("---\n", 2)[1]
    assert re.search(rf"(?m)^name: {NAME}$", header)
    description = re.search(r"(?m)^description: (.+)$", header)[1]
    assert 1 <= len(description) <= 1024 and len(NAME) <= 64
    assert {p.stem for p in (ROOT / "packages").glob("*.zip")} == {*SETUP, "openai-plugin"}
    for platform in SETUP:
        with ZipFile(ROOT / "packages" / f"{platform}.zip") as archive:
            entry = "PROJECT_INSTRUCTIONS.md" if platform == "chatgpt" else "SKILL.md"
            names = {f"{NAME}/{n}" for n in (*GUIDES, "SETUP.md", "THIRD_PARTY_NOTICES.md", "LICENSE", entry)}
            assert set(archive.namelist()) == names and archive.testzip() is None
            for name in names:
                scan(archive.read(name), name)
            for document in ("LICENSE", "THIRD_PARTY_NOTICES.md"):
                assert archive.read(f"{NAME}/{document}") == (ROOT / document).read_bytes()
            body = archive.read(f"{NAME}/{entry}").decode()
            expected = skill.split("---\n", 2)[2].lstrip() if platform == "chatgpt" else skill
            assert body == expected
            for guide in GUIDES:
                assert archive.read(f"{NAME}/{guide}") == (SKILL / guide).read_bytes()
            print(f"PASS {platform}: source parity, licence and archive scan")

    expected_paths = {
        "plugin.json": ROOT / "plugin/plugin.json",
        "assets/icon.svg": ROOT / "plugin/assets/icon.svg",
        "LICENSE": ROOT / "LICENSE",
        "THIRD_PARTY_NOTICES.md": ROOT / "THIRD_PARTY_NOTICES.md",
        **{f"skills/{NAME}/{name}": SKILL / name for name in SKILL_FILES},
    }
    with ZipFile(ROOT / "packages/openai-plugin.zip") as archive:
        assert set(archive.namelist()) == expected_paths.keys() and archive.testzip() is None
        for name, path in expected_paths.items():
            data = archive.read(name)
            assert data == path.read_bytes(), name
            scan(data, name)
        manifest = json.loads(archive.read("plugin.json"))
        presentation = manifest["extensions"]["com.openai"]["interface"]
        assert len(presentation["displayName"]) <= 30 and len(presentation["shortDescription"]) <= 30
        assert len(presentation["defaultPrompt"]) <= 3
        assert all(len(p) <= 128 for p in presentation["defaultPrompt"])
        for field in ("logo", "composerIcon"):
            assert presentation[field][2:] in expected_paths
        from xml.etree import ElementTree
        icon = ElementTree.fromstring(archive.read("assets/icon.svg"))
        assert icon.attrib["width"] == icon.attrib["height"] and int(icon.attrib["width"]) >= 48
        print("PASS OpenAI plugin: portable manifest, asset, source parity and archive scan")


def check_adaptive_cases():
    workflow = (SKILL / "WORKFLOW.md").read_text()
    profile_section = workflow.split("## Product profiles", 1)[1].split("## Finish", 1)[0]
    profiles = {
        product: (question, evidence, output, qa)
        for line in profile_section.splitlines() if line.startswith("| ") and not line.startswith("| Product |")
        for product, question, evidence, output, qa in [line.strip("| ").split(" | ")]
    }
    scenarios = (ROOT / "examples/SCENARIOS.md").read_text()
    primary_types = set()
    for line in scenarios.splitlines():
        if not line.startswith("| P") or line.startswith("| Product"):
            continue
        case, primary, secondary, _brief, question, evidence, output, qa = line.strip("| ").split(" | ")
        primary_types.add(primary)
        expected = profiles[primary]
        secondary_expectation = expected if secondary == "—" else profiles[secondary]
        assert question.casefold() in expected[0].casefold(), case
        for cue, reference in zip((evidence, output, qa), secondary_expectation[1:]):
            assert cue.casefold() in reference.casefold(), (case, cue)
        print(f"PASS {case}: profile follow-up, evidence, deliverable and QA")

    assert len(profiles) == 9 and primary_types == profiles.keys()
    assert "Explicit public search requirement" in workflow
    assert "Pre-sales work stays" in workflow
    assert "cite it and move on" in (SKILL / "INTAKE.md").read_text()
    prompts = (SKILL / "PROMPTS.md").read_text()
    assert "Keep dated working notes separate from the approved client summary" in prompts
    fields = (
        "Scope and revision", "Fixed requirements", "Exclusions and prohibitions",
        "Approved decisions", "Open questions and evidence gaps", "Progress and next action",
    )
    for field in fields:
        assert f"- **{field}:**" in prompts, field
    print("PASS six-field manual handoff contract")


if __name__ == "__main__":
    verify()
    check_adaptive_cases()
