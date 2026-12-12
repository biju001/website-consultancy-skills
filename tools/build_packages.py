"""Build standalone review ZIPs using Python's standard library."""
from pathlib import Path
from zipfile import ZIP_DEFLATED, ZipFile, ZipInfo

ROOT = Path(__file__).resolve().parents[1]
NAME = "community-website-consultancy"
GUIDES = ("INTAKE.md", "WORKFLOW.md", "PROMPTS.md")
SETUP = {
    "chatgpt": "Extract this ZIP. Paste PROJECT_INSTRUCTIONS.md into a private Project's settings. Add the three Markdown guides as sources, or paste the relevant excerpts in a chat.",
    "gemini": "In Gemini Web, use Customize → Skills → Create → Upload and choose this ZIP where supported. Use ordinary chat. For individual uploads, paste the body of SKILL.md and add INTAKE.md, WORKFLOW.md and PROMPTS.md. For Deep Research paste the approved task and references separately. If upload is unavailable, extract and paste the instructions and guides.",
    "claude": "Use Customize → Skills → Create skill → Upload a skill where available with code execution enabled. Otherwise extract the ZIP, paste SKILL.md instructions and use the three guides as Project Knowledge or chat references.",
    "codex": "Extract the top-level community-website-consultancy folder into your project's .agents/skills. Start a new turn and invoke the skill by name. This package contains Markdown only.",
}
SKILL = ROOT / "skills" / NAME
SKILL_FILES = ("SKILL.md", *GUIDES)


def add_entry(archive, name, data):
    archive.writestr(ZipInfo(name), data, compress_type=ZIP_DEFLATED)


def build():
    manifest = (SKILL / "SKILL.md").read_text()
    instructions = manifest.split("---\n", 2)[2].lstrip()
    for platform, setup in SETUP.items():
        files = {name: (SKILL / name).read_text() for name in GUIDES}
        files["SETUP.md"] = "# Setup\n\n" + setup + "\n\nReleased under MIT for original community materials. See LICENSE.\n"
        files["LICENSE"] = (ROOT / "LICENSE").read_text()
        files["THIRD_PARTY_NOTICES.md"] = (ROOT / "THIRD_PARTY_NOTICES.md").read_text()
        if platform == "chatgpt":
            files["PROJECT_INSTRUCTIONS.md"] = instructions
        else:
            files["SKILL.md"] = manifest
        with ZipFile(ROOT / "packages" / f"{platform}.zip", "w", ZIP_DEFLATED) as archive:
            for name, content in sorted(files.items()):
                add_entry(archive, f"{NAME}/{name}", content)

    with ZipFile(ROOT / "packages" / "openai-plugin.zip", "w", ZIP_DEFLATED) as archive:
        for filename in ("plugin.json", "assets/icon.svg"):
            add_entry(archive, filename, (ROOT / "plugin" / filename).read_bytes())
        for filename in ("LICENSE", "THIRD_PARTY_NOTICES.md"):
            add_entry(archive, filename, (ROOT / filename).read_bytes())
        for filename in SKILL_FILES:
            add_entry(archive, f"skills/{NAME}/{filename}", (SKILL / filename).read_bytes())


if __name__ == "__main__":
    build()
