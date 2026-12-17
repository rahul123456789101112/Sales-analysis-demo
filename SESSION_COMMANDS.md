# Session Commands — copy & paste, in order

Replace `<your-username>` with your GitHub username.
Works in Git Bash, Mac Terminal, CMD and PowerShell.
Lines starting with `#` are notes — do not paste them.

---

## Step 0 — Setup (once per computer)
```bash
git --version
git config --global user.name "Your Name"
git config --global user.email "your-github-email@example.com"
```

---

## Demo 1 — Put your project on GitHub
**On github.com:** `+` → New repository → name `sales-analysis-demo` → Public → Create repository.
(Do not tick "Add a README file".)

```bash
cd Desktop/git-demo-session
git init
git status
git add .
git commit -m "First commit: sales data and analysis"
git branch -M main
git remote add origin https://github.com/<your-username>/sales-analysis-demo.git
git push -u origin main
```
Refresh GitHub — your files are there.

---

## Demo 2 — Write the README and push again
```bash
python analysis.py
```
*Mac: `python3 analysis.py`*

Open `README_final_example.md`, copy everything, paste it into `README.md`, save. Then:
```bash
git status
git add README.md
git commit -m "Write README"
git push
```
Refresh GitHub — the README shows on the front page with the chart.

---

## Demo 3 — Improve the README with AI
1. Open `ai_prompts.md` → copy Prompt 1.
2. Paste it into the AI tool, with the output of `python analysis.py`.
3. Check every number. Paste the bullets under **Key Insights** in `README.md`. Save.

```bash
git add README.md
git commit -m "Improve README with AI"
git push
```

---

## Two more commands
```bash
# download a project from GitHub
git clone https://github.com/<your-username>/sales-analysis-demo.git
# get the latest changes before you start work
git pull
```

---

## Folder commands
| Task | Git Bash / Mac / PowerShell | CMD |
|---|---|---|
| Where am I? | `pwd` | `cd` |
| List files | `ls` | `dir` |
| Go into a folder | `cd folder-name` | `cd folder-name` |
| Go up one folder | `cd ..` | `cd ..` |

---

## If you see this… (common mistakes)
| You see | Why | Fix |
|---|---|---|
| `fatal: not a git repository` | Wrong folder, or `git init` not run | `pwd`, then `cd Desktop/git-demo-session`, then `git init` |
| `Nothing specified, nothing added.` | Typed `git add` without the dot | `git add .` |
| `Author identity unknown` | Step 0 skipped | Run the two `git config` lines, then commit again |
| A strange editor opens after `git commit` | Forgot `-m "message"` | Press `Esc`, type `:wq`, press `Enter` |
| `no changes added to commit` | Ran commit before add | `git add README.md`, then commit |
| `error: remote origin already exists.` | Ran `git remote add` twice | `git remote set-url origin <correct link>` |
| `Repository not found` | Typo in the GitHub link or username | `git remote set-url origin <correct link>` |
| `! [rejected] main -> main (fetch first)` | Ticked "Add a README" on GitHub | Delete the GitHub repo and create it again without the tick |
| `error: src refspec main does not match any` | No commit yet, or branch not renamed | Commit first, then `git branch -M main` |
| `No such file or directory: 'data/sales_small.csv'` | Ran Python from the wrong folder | `cd Desktop/git-demo-session` |
| `python: command not found` (Mac) | Mac uses python3 | `python3 analysis.py` |
| README saved as `README.md.txt` | Notepad added .txt | Save as type → All files, name it `README.md` |
| Screen stops with `:` after `git diff` | Long output | Press `q` |
