import json
import shutil
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]

class CLITest(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)
        self.root = Path(self.tmp.name) / "repo"
        shutil.copytree(ROOT, self.root, ignore=shutil.ignore_patterns(".git", "build", "__pycache__"))
        self.cli = self.root / "scripts/playbook.py"

    def run_cli(self, *args, ok=True):
        result = subprocess.run([sys.executable, str(self.cli), *args],
                                cwd=self.root, text=True, capture_output=True)
        if ok:
            self.assertEqual(result.returncode, 0, result.stdout + result.stderr)
        else:
            self.assertNotEqual(result.returncode, 0)
        return result.stdout

    def test_lifecycle(self):
        self.run_cli("check")
        self.run_cli("add", "--topic", "graphs", "--id", "200", "--name", "Number of Islands",
                     "--difficulty", "medium", "--pattern", "DFS", "--pattern", "BFS")
        p = self.root / "09-Graphs/problems/0200-Number-of-Islands"
        self.assertTrue((p / "solution.cpp").is_file())
        self.assertIn("Number of Islands", (p / "solution.md").read_text())
        def metadata():
            return json.loads((p / "problem.json").read_text())
        self.assertEqual(metadata()["status"], "draft")
        self.assertIn("lc-200", self.run_cli("list", "--topic", "graphs"))
        self.run_cli("add", "--topic", "trees", "--id", "0200", "--name", "Duplicate", ok=False)
        self.run_cli("solve", "lc-200", "--method", "independent", "--confidence", "medium", "--date", "2026-01-01")
        self.assertEqual(metadata()["next_review"], "2026-01-02")
        self.assertIn("lc-200", self.run_cli("due", "--date", "2026-01-02"))
        self.assertNotIn("lc-200", self.run_cli("due", "--date", "2026-01-01"))
        self.run_cli("revise", "lc-200", "--result", "pass", "--confidence", "high", "--date", "2026-01-02")
        self.assertEqual(metadata()["next_review"], "2026-01-04")
        self.run_cli("revise", "lc-200", "--result", "fail", "--confidence", "low", "--date", "2026-01-04")
        self.assertEqual(metadata()["next_review"], "2026-01-05")
        self.assertEqual(metadata()["review_stage"], 0)
        self.assertEqual(metadata()["method"], "independent")
        self.run_cli("check")
        self.assertIn("**Independent:** 1", (self.root / "PROGRESS.md").read_text())
        with (self.root / "PROGRESS.md").open("a") as f:
            f.write("stale")
        self.run_cli("check", ok=False)
        self.run_cli("refresh")
        self.run_cli("check")

    def test_codeforces_and_invalid_id(self):
        self.run_cli("add", "--topic", "arrays", "--platform", "cf", "--id", "1900A", "--name", "Demo")
        self.assertTrue((self.root / "01-Arrays/problems/CF-1900A-Demo/problem.json").is_file())
        self.assertIn("cf-1900a", self.run_cli("list"))
        self.run_cli("add", "--topic", "arrays", "--id", "../bad", "--name", "Demo", ok=False)
        self.run_cli("revise", "cf-1900a", "--result", "fail", "--confidence", "low", ok=False)
        self.run_cli("check")

@unittest.skipUnless(shutil.which("g++"), "g++ unavailable")
class CppTest(unittest.TestCase):
    def test_coin_change(self):
        source = ROOT / "10-Dynamic-Programming/problems/0322-Coin-Change/solution.cpp"
        if not source.exists():
            self.skipTest("Coin Change demo removed")
        with tempfile.TemporaryDirectory() as temp:
            temp = Path(temp)
            driver = temp / "test.cpp"
            driver.write_text('#define PLAYBOOK_TEST\n#include "' + str(source) + '"\n' + """
int main() {
    vector<pair<vector<int>,int>> cases = {
        {{1,2,5},11}, {{2},3}, {{2},0}, {{5},5}, {{1,3,4},6}, {{9},3}
    };
    vector<int> expected = {3,-1,0,1,2,-1};
    for (size_t i=0; i<cases.size(); ++i) {
        auto [coins, a] = cases[i];
        assert(bruteForce(coins, a) == expected[i]);
        assert(memoized(coins, a) == expected[i]);
        assert(Solution().coinChange(coins, a) == expected[i]);
    }
    vector<int> c = {1};
    assert(Solution().coinChange(c, 10000) == 10000);
}
""")
            binary = temp / "test"
            subprocess.run(["g++", "-std=c++17", "-Wall", "-Wextra", "-Werror",
                            str(driver), "-o", str(binary)], check=True)
            subprocess.run([str(binary)], check=True)
            local = temp / "coin"
            subprocess.run(["g++", "-std=c++17", "-Wall", "-Wextra", "-Werror",
                            str(source), "-o", str(local)], check=True)
            result = subprocess.run([str(local)], input="3 11\n1 2 5\n",
                                    text=True, capture_output=True, check=True)
            self.assertEqual(result.stdout.strip(), "3")

    def test_reference_implementations_compile(self):
        for src in sorted(ROOT.glob("*/implementations/*.cpp")):
            with self.subTest(file=src.name):
                subprocess.run(["g++", "-std=c++17", "-Wall", "-Wextra", "-Werror",
                                "-fsyntax-only", str(src)], check=True)

if __name__ == "__main__":
    unittest.main()
