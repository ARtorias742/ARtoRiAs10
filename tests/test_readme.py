"""Validate the portfolio README and referenced assets."""
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
README = (ROOT / "README.md").read_text()


def test_readme_identifies_account_without_personal_name():
    assert "Artorias742" in README
    assert "Gaurav" not in README


def test_assets_exist():
    for svg in (ROOT / "assets").glob("*.svg"):
        assert svg.exists()
        assert "Gaurav" not in svg.read_text()
