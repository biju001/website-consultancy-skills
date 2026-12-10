"""Build standalone review ZIPs using Python's standard library."""
from pathlib import Path
from zipfile import ZipFile, ZIP_DEFLATED

ROOT = Path(__file__).resolve().parents[1]
NAME = "community-website-consultancy"
GUIDES = ("INTAKE.md", "WORKFLOW.md", "PROMPTS.md")
SETUP = {
    "chatgpt": "Extract this ZIP. Paste PROJECT_INSTRUCTIONS.md into a private Project's settings. Add the three Markdown guides as sources, or paste the relevant excerpts in a chat.",
    "gemini": "In Gemini Web, use Customize → Skills → Create → Upload and choose this ZIP where supported. Use ordinary chat. For Deep Research paste the approved task and references separately. If upload is unavailable, extract and paste the instructions and guides.",
    "claude": "Use Customize → Skills → Create skill → Upload a skill where available with code execution enabled. Otherwise extract the ZIP, paste SKILL.md instructions and use the three guides as Project Knowledge or chat references.",
    "codex": "Extract the top-level community-website-consultancy folder into your project's .agents/skills. Start a new turn and invoke the skill by name. This package contains Markdown only.",
}
INSTRUCTIONS = """# Community website consultancy

Created by Iqram Ahmed. [Portfolio](https://iqramahmed.com/) · [LinkedIn](https://www.linkedin.com/in/iqramahmed/)

Run the linked workflow for a scoped website consultancy task.
Read [intake](INTAKE.md), [workflow](WORKFLOW.md) and [prompt guidance](PROMPTS.md)
as needed. Read authorised documents before asking focused questions. Select only
approved modules. Keep competitors and inspiration separate. Cite observations.
Keep sensitive inputs local unless sharing has been approved.
"""


def build():
    for platform, setup in SETUP.items():
        files = {name: (ROOT / "guides" / name).read_text() for name in GUIDES}
        files["SETUP.md"] = "# Setup\n\n" + setup + "\n\nReleased under MIT for original community materials. See LICENSE.\n"
        files["LICENSE"] = (ROOT / "LICENSE").read_text()
        files["THIRD_PARTY_NOTICES.md"] = (ROOT / "THIRD_PARTY_NOTICES.md").read_text()
        if platform == "chatgpt":
            files["PROJECT_INSTRUCTIONS.md"] = INSTRUCTIONS
        else:
            files["SKILL.md"] = (
                f"---\nname: {NAME}\ndescription: Guide basic website client intake and scoped review.\n---\n\n"
                + INSTRUCTIONS
            )
        with ZipFile(ROOT / "packages" / f"{platform}.zip", "w", ZIP_DEFLATED) as archive:
            for name, content in sorted(files.items()):
                archive.writestr(f"{NAME}/{name}", content)


if __name__ == "__main__":
    build()
