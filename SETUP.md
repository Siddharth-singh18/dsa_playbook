# Linux setup — Hinglish

## 1. ZIP extract karna
Downloads me ZIP save karo, file manager se Extract Here karo, phir terminal me folder open karo.
Example: `cd ~/Downloads/DSA-Playbook`. Actual extracted path alag ho sakta hai.

```bash
sudo apt update
sudo apt install git g++ python3
python3 --version
g++ --version
code .
```

code . tabhi chalega jab VS Code ka command available ho. Otherwise File > Open Folder se open karo. Python 3.9+ use karo.

## 2. Daily flow
1. Topic select karo. `python3 scripts/playbook.py add --help` me saare keys hain.
2. Question ke liye CLI se folder create karo:
   ```bash
   python3 scripts/playbook.py add --topic trees --id 104 --name "Maximum Depth of Binary Tree" --difficulty easy --pattern DFS
   ```
3. Pehle khud socho; constraint, observation, brute force aur optimal idea likho. Easy questions par short notes enough hain.
4. solution.cpp me code likho; solution.md me actual thinking aur mistakes.
5. Test karo. LeetCode ke liye local main() submit mat karo.
6. Jab solve ho jaye:
   ```bash
   python3 scripts/playbook.py solve lc-104 --method independent --confidence high
   ```
   Agar hint liya tha to method hint; editorial dekha tha to method editorial.
7. Review: `python3 scripts/playbook.py due`. Notes dekhe bina solve karo.
   ```bash
   python3 scripts/playbook.py revise lc-104 --result pass --confidence high
   ```
   Nahi hua? pass ki jagah fail. Confidence honestly choose karo.

## 3. C++ compile / run
Repo root se:
```bash
mkdir -p build
g++ -std=c++17 -Wall -Wextra -g 10-Dynamic-Programming/problems/0322-Coin-Change/solution.cpp -o build/coin
./build/coin
```
Input type karo: first line 3 11, next line 1 2 5. Output 3.
Sanitizer debugging: g++ command me -fsanitize=address,undefined add karo (debug builds ke liye).
build/ gitignore me hai; binary push karne ki zaroorat nahi.

## 4. GitHub
GitHub website par blank DSA-Playbook repo banao, public/private khud choose karo. README initialize mat karo.
First-time identity (apni actual details):
```bash
git config --global user.name "Your Name"
git config --global user.email "your-email@example.com"
git init
git add .
git commit -m "chore: initialize DSA playbook"
git branch -M main
git remote add origin https://github.com/YOUR-USERNAME/DSA-Playbook.git
git push -u origin main
```
Authentication GitHub ke supported credential flow se karo; passwords/tokens files me mat rakho.

Aage daily:
```bash
python3 scripts/playbook.py check
git status
git add .
git diff --cached
git commit -m "solve(trees): LC 104 maximum depth"
git push
```

## 5. Tracking kaise work karta hai?
problem.json source of truth hai. CLI folder banate hi draft register karta hai; solve command hi solved count badhata hai.
README, PROGRESS aur REVISION automatically change hote hain. GitHub Actions unko validate karta hai aur smoke tests chalata hai. Agar manual metadata change kiya ho to refresh run karo. GitHub Actions tab me failures dekhna. Workflow khud GitHub par writes/push nahi karta.

## 6. Demo reset (optional)
Included Coin Change example editorial-assisted solve ke roop me tracked hai. Agar zero se stats start karne hain, pehle us folder ka backup le lo, phir repo ke bahar move karo:
```bash
mv 10-Dynamic-Programming/problems/0322-Coin-Change ../coin-change-demo
python3 scripts/playbook.py refresh
```
Note: example remove karne par tests ka Coin Change compile case automatically skip hota hai. Patterns guide ka demo link bhi hata dena.

## 7. Best habits
- Easy: 2–5 min notes; medium: 5–10 min; hard: jitni genuine understanding ke liye zaroori.
- Ek problem ek hi folder me; multi-topic problems ko patterns me link karo.
- State, recurrence, invariant aur correctness par focus; code ratna nahi.
- Har week due revisions aur ek naye related problem par kaam karo.
