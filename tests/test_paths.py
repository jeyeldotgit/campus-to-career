import unittest

from app.core.paths import BACKEND_ROOT, get_storage_paths


class TestStoragePaths(unittest.TestCase):
    def test_backend_root_is_repo(self) -> None:
        self.assertTrue((BACKEND_ROOT / "app").is_dir())
        self.assertTrue((BACKEND_ROOT / "app" / "main.py").is_file())

    def test_default_layout(self) -> None:
        paths = get_storage_paths()
        self.assertEqual(paths.raw_dir, BACKEND_ROOT / "data" / "raw")
        self.assertEqual(paths.processed_dir, BACKEND_ROOT / "data" / "processed")
        self.assertEqual(paths.exports_dir, BACKEND_ROOT / "exports")

    def test_raw_is_under_data_root(self) -> None:
        paths = get_storage_paths()
        self.assertTrue(str(paths.raw_dir).replace("\\", "/").endswith("data/raw"))


if __name__ == "__main__":
    unittest.main()
