import importlib.util
from pathlib import Path
import tempfile
import unittest
from unittest.mock import patch

spec = importlib.util.spec_from_file_location("offer_installer", Path(__file__).parents[1] / "scripts/install.py")
installer = importlib.util.module_from_spec(spec)
spec.loader.exec_module(installer)


class InstallerTests(unittest.TestCase):
    def test_dry_run_has_no_writes_or_downloads(self):
        with tempfile.TemporaryDirectory() as td:
            destination = Path(td) / "skills"
            with patch.object(installer, "fetch_upstream") as fetch:
                targets = installer.install(destination, dry_run=True)
            self.assertEqual(len(targets), 4)
            fetch.assert_not_called()
            self.assertFalse(destination.exists())

    def test_existing_skill_blocks_all_changes(self):
        with tempfile.TemporaryDirectory() as td:
            destination = Path(td) / "skills"
            existing = destination / "get-offer"
            existing.mkdir(parents=True)
            marker = existing / "profile.md"
            marker.write_text("private original", encoding="utf-8")
            with patch.object(installer, "fetch_upstream") as fetch:
                with self.assertRaises(ValueError):
                    installer.install(destination)
            fetch.assert_not_called()
            self.assertEqual(marker.read_text(), "private original")
            self.assertEqual(list(destination.iterdir()), [existing])

    def test_fetch_failure_leaves_destination_absent(self):
        with tempfile.TemporaryDirectory() as td:
            destination = Path(td) / "skills"
            with patch.object(installer, "fetch_upstream", side_effect=ValueError("offline")):
                with self.assertRaises(ValueError):
                    installer.install(destination)
            self.assertFalse(destination.exists())

    def test_install_preserves_resources_without_git_or_private_local_data(self):
        with tempfile.TemporaryDirectory() as td:
            root = Path(td)
            sources = {}
            for name in installer.UPSTREAMS:
                source = root / "upstream" / name
                (source / "references").mkdir(parents=True)
                (source / "SKILL.md").write_text("official snapshot", encoding="utf-8")
                (source / "references/rules.md").write_text("resource", encoding="utf-8")
                (source / ".git").mkdir()
                (source / ".git/config").write_text("git config")
                sources[name] = source
            destination = root / "skills"
            with patch.object(installer, "fetch_upstream", side_effect=lambda n, w: sources[n]):
                targets = installer.install(destination)
            for target in targets.values():
                self.assertTrue((target / "SKILL.md").is_file())
            for name in installer.UPSTREAMS:
                self.assertTrue((targets[name] / "references/rules.md").is_file())
                self.assertFalse((targets[name] / ".git").exists())


if __name__ == "__main__":
    unittest.main()
