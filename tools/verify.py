"""Check standalone upload layouts and scan release candidates."""
import re
from zipfile import ZipFile
from build_packages import ROOT, NAME, GUIDES, SETUP

PATTERN = re.compile(
    rb"[/]Users[/]|imms\.org\.uk|BEGIN [A-Z ]*PRIVATE KEY|"
    rb"gh[pousr]_[A-Za-z0-9]{30,}|github_pat_[A-Za-z0-9_]{35,}|"
    rb"AKIA[A-Z0-9]{16}|sk-[A-Za-z0-9_-]{24,}", re.I
)


def scan(data, name):
    assert not PATTERN.search(data), name


def verify():
    for p in ROOT.rglob("*"):
        if p.is_file() and ".git" not in p.parts and "__pycache__" not in p.parts and p.suffix != ".zip":
            scan(p.read_bytes(), p)
    assert {p.stem for p in (ROOT / "packages").glob("*.zip")} == SETUP.keys()
    for platform in SETUP:
        with ZipFile(ROOT / "packages" / f"{platform}.zip") as archive:
            entry = "PROJECT_INSTRUCTIONS.md" if platform == "chatgpt" else "SKILL.md"
            names = {f"{NAME}/{n}" for n in (*GUIDES, "SETUP.md", "THIRD_PARTY_NOTICES.md", "LICENSE", entry)}
            assert set(archive.namelist()) == names and archive.testzip() is None
            for name in names:
                scan(archive.read(name), name)
            for document in ("LICENSE", "THIRD_PARTY_NOTICES.md"):
                assert archive.read(f"{NAME}/{document}") == (ROOT / document).read_bytes()
            body = archive.read(f"{NAME}/{entry}")
            assert b"https://iqramahmed.com/" in body and b"linkedin.com/in/iqramahmed/" in body
            for guide in GUIDES:
                assert archive.read(f"{NAME}/{guide}") == (ROOT / "guides" / guide).read_bytes()
            if platform != "chatgpt":
                assert archive.read(f"{NAME}/{entry}").startswith(f"---\nname: {NAME}\n".encode())
            print(f"PASS {platform}: standalone archive layout and content scan")


if __name__ == "__main__":
    verify()
