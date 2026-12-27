from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]


def test_project_foundation_files_exist():
    assert (ROOT / "README.md").is_file()
    assert (ROOT / ".env.example").is_file()
    assert (ROOT / "docker-compose.yml").is_file()
    assert (ROOT / "docs/architecture/overview.md").is_file()
