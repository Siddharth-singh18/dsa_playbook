# DSA Playbook

A local-first, C++17 problem-solving knowledge base. Code + intuition + patterns + revision, not just a collection of accepted submissions.

## Progress

<!-- STATS:START -->

**Solved:** 2 · **Independent:** 0 · **Drafts:** 0

| Topic | Solved | Drafts |
|---|---:|---:|
| [Arrays](01-Arrays/notes.md) | 0 | 0 |
| [Strings](02-Strings/notes.md) | 0 | 0 |
| [Binary-Search](03-Binary-Search/notes.md) | 0 | 0 |
| [Linked-List](04-Linked-List/notes.md) | 0 | 0 |
| [Stack-and-Queue](05-Stack-and-Queue/notes.md) | 0 | 0 |
| [Recursion-and-Backtracking](06-Recursion-and-Backtracking/notes.md) | 0 | 0 |
| [Trees](07-Trees/notes.md) | 0 | 0 |
| [Heaps](08-Heaps/notes.md) | 0 | 0 |
| [Graphs](09-Graphs/notes.md) | 1 | 0 |
| [Dynamic-Programming](10-Dynamic-Programming/notes.md) | 1 | 0 |
| [Greedy](11-Greedy/notes.md) | 0 | 0 |
| [Tries](12-Tries/notes.md) | 0 | 0 |
| [Bit-Manipulation](13-Bit-Manipulation/notes.md) | 0 | 0 |
| [Maths](14-Maths/notes.md) | 0 | 0 |
| [Range-Queries](15-Range-Queries/notes.md) | 0 | 0 |
| [Sorting](16-Sorting/notes.md) | 0 | 0 |

The included Coin Change demo is classified as editorial, not an independent achievement. Remove it if you want a zero-start tracker.

<!-- STATS:END -->

## Quick start (Ubuntu / Linux)

Extract the ZIP, open a terminal inside this directory and run:

```bash
sudo apt update
sudo apt install git g++ python3
python3 scripts/playbook.py check
python3 scripts/playbook.py list
```

Python 3.9+ and g++ with C++17 support are enough. No pip packages needed.

## Add a problem

```bash
python3 scripts/playbook.py add --topic graphs --id 200   --name "Number of Islands" --difficulty medium   --pattern DFS --pattern BFS
```

This creates a draft in `09-Graphs/problems/0200-Number-of-Islands/`, containing `solution.cpp`, `solution.md` and `problem.json` (machine-readable metadata). Default platform is LC; for Codeforces, use `--platform cf --id 1900A`. Run `python3 scripts/playbook.py add --help` for all topic keys/options.

Optional: add the official problem URL with `--url "https://..."`. Fill the URL yourself rather than relying on invented slugs.

## Solve and revise

```bash
# After implementing and testing it:
python3 scripts/playbook.py solve lc-200 --method independent --confidence medium
python3 scripts/playbook.py due
# After a genuine review attempt:
python3 scripts/playbook.py revise lc-200 --result pass --confidence high
python3 scripts/playbook.py stats
```

Choose `hint` or `editorial` honestly if your first solve needed help. The original method stays unchanged during revisions. Use `--result fail` if you could not solve again. The next review is scheduled from the day you actually reviewed. You can use `--date YYYY-MM-DD` for a historical entry.

The CLI refreshes README statistics, PROGRESS.md and REVISION.md automatically. If you edit problem.json manually, run `python3 scripts/playbook.py refresh`. Drafts are not counted as solved.

## Compile locally

```bash
mkdir -p build
g++ -std=c++17 -Wall -Wextra -O2 10-Dynamic-Programming/problems/0322-Coin-Change/solution.cpp -o build/coin
printf '3 11\n1 2 5\n' | ./build/coin
# Expected: 3
```

For LeetCode submission, use the judge-compatible class/function indicated in the notes, not the local main(). For CP questions with multiple test cases, adapt the generated boilerplate.

## Repository sections

- Topic directories: concepts, `implementations/`, and `problems/`.
- [Patterns](PATTERNS.md): recognition guide and problem links.
- [Progress](PROGRESS.md): generated table; distinguish independent vs assisted solutions.
- [Revision](REVISION.md): generated upcoming-review queue.
- [Templates](templates/): reusable C++ and Markdown.
- [Setup guide](SETUP.md): detailed Hinglish Linux, VS Code and Git workflow.
- `scripts/playbook.py`: add, solve, revise, list, due, refresh, stats, check.
- GitHub Actions: validates metadata/generated stats and runs tests automatically on pushes / pull requests; read-only, no bot commits.

## Test

```bash
python3 -m unittest discover -s tests -v
python3 scripts/playbook.py check
```

The included example is from the editorial-assisted category for demonstration, not evidence of your actual work. Implementations are starter references; expand them as you learn.

## Push to your GitHub (only when ready)

Create a blank GitHub repository (without an initial README), then:

```bash
git init
git add .
git commit -m "chore: initialize DSA playbook"
git branch -M main
git remote add origin https://github.com/YOUR-USERNAME/DSA-Playbook.git
git push -u origin main
```

Replace YOUR-USERNAME first. No remote or GitHub publication is configured in this ZIP.
