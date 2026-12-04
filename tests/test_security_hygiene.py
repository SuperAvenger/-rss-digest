import re
import subprocess
import unittest
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parents[1]


class SecurityHygieneTests(unittest.TestCase):
    def test_no_hardcoded_feishu_webhook(self):
        pat = re.compile(r"https://open\.feishu\.cn/open-apis/bot/v2/hook/[A-Za-z0-9\-_]{12,}")
        for path in REPO_ROOT.rglob("*"):
            if not path.is_file() or ".git" in path.parts:
                continue
            if path.suffix in (".py", ".md", ".yml", ".yaml", ".json"):
                text = path.read_text(encoding="utf-8", errors="ignore")
                matches = [m.group(0) for m in pat.finditer(text) if "your-token" not in m.group(0)]
                self.assertEqual(matches, [], f"Found hardcoded Feishu webhook in {path.name}")

    def test_no_tracked_pyc_files(self):
        res = subprocess.run(
            ["git", "ls-files", "*.pyc"],
            cwd=REPO_ROOT,
            capture_output=True,
            text=True,
            check=True,
        )
        tracked = [line for line in res.stdout.splitlines() if line.strip()]
        self.assertEqual(tracked, [])


if __name__ == "__main__":
    unittest.main()
