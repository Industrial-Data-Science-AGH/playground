# How to GIT by knocek

---

## Usefull knowledge:

- [Git cheat-sheet](https://git-scm.com/cheat-sheet) - official documentation page
- [Learn git in browser](https://learngitbranching.js.org/?locale=pl) - playground
- [W3schools](https://www.w3schools.com/git/) - classic website to learn basics of everything
- [Pro Git book](https://git-scm.com/book/en/v2) - free official book, everything you ever wanted to know about Git
- [GitHub Docs](https://docs.github.com/en/get-started) - official GitHub documentation
- [Oh Shit, Git!?!](https://ohshitgit.com/) - how to get out of common Git trouble

---

## Table of contents
1. [Differences between Git, GitHub and GitLab](#1-differences-between-git-github-and-gitlab)
2. [Setup](#2-setup)
3. [Basic concepts](#3-basic-concepts)
4. [Your first repository - the daily workflow](#4-your-first-repository--the-daily-workflow)
5. [The .gitignore file](#5-the-gitignore-file)
6. [Branches](#6-branches)
7. [Merge conflicts and how to solve them](#7-merge-conflicts-and-how-to-solve-them)
8. [GitHub - the remote repository](#8-github--the-remote-repository)
9. [Teamwork: pull requests](#9-teamwork-pull-requests)
10. [Undoing things - "help, I broke it!"](#10-undoing-things--help-i-broke-it)
11. [Good practices](#11-good-practices)
12. [Command cheat sheet](#12-command-cheat-sheet)
13. [Exercises](#13-exercises)

---

## 1. Differences between Git, GitHub and GitLab

- Core Functions: Git is the underlying version control system, while GitHub and GitLab are web-based platforms that host Git repositories and provide collaboration tools.
- Hosting Models: GitHub is primarily a cloud-based service (SaaS) owned by Microsoft, whereas GitLab offers both SaaS and robust self-hosted options for greater control.
- CI/CD Integration: GitLab is renowned for its built-in, all-in-one DevOps platform with native CI/CD, while GitHub leverages GitHub Actions for automation.
- Community Focus: GitHub is the hub for open-source projects and social coding, making it ideal for public collaboration.
- Workflow: Git manages the history of your code locally; GitHub and GitLab facilitate sharing, code review (Pull/Merge Requests), and project management

| | **Git** | **GitHub** | **GitLab** |
|---|---|---|---|
| What is it? | A program on your computer | A website / cloud service | A website / cloud service **or** your own server |
| Main job | Tracks the history of your files (version control) | Hosts repositories, collaboration | Hosts repositories, collaboration, full DevOps |
| Works offline? | ✅ Yes | ❌ No | ❌ No (unless self-hosted in your network) |
| Code review | - | Pull Request (PR) | Merge Request (MR) |
| Automation | - | GitHub Actions | GitLab CI/CD |
| Analogy | A **camera** that takes snapshots (commits) of your project | A **cloud photo album** where you share your snapshots | The same cloud album - but you can also keep it **in your own house** |

Git lets you:
- go back to any earlier version of your project,
- see **who** changed **what**, **when** and **why**,
- work on the same code with other people without emailing each other `project_final_v2_FIXED.zip` 😅.

> 💡 The Git commands in this guide work exactly the same with GitHub, GitLab or Bitbucket. Only the website part (buttons, menus) differs.

---

## 2. Setup

Check you git version and if git works:
```bash
git --version
```

### Local configuration (one time only)
Git signs every commit with your name and e-mail. Use the same e-mail as on GitHub.
```bash
git config --global user.name "Your Name"
git config --global user.email "your@email.com"
git config --global init.defaultBranch main     # the main branch will be called "main"
git config --global core.editor "code --wait"   # optional: VS Code as the editor
```
See your settings: `git config --list`

> 💡 Don't want your real e-mail to be public? On GitHub go to **Settings → Emails**, enable *Keep my email address private* and use the address like `12345+login@users.noreply.github.com`.

---

## 3. Basic concepts

| Concept | Meaning |
|---|---|
| **Repository (repo)** | A project folder whose history Git tracks (hidden `.git` subfolder) |
| **Commit** | A "snapshot" of your files at a given moment + a message describing the change |
| **Staging area** | A "waiting room" where you collect changes for the next commit |
| **Branch** | An independent line of development |
| **`main`** | The main branch of the project (often `master` in older projects) |
| **Remote** | A copy of the repository on a server, e.g. GitHub (by default called `origin`) |
| **Clone** | Downloading a whole repository from a server to your computer |
| **Push / Pull** | Sending commits to the server / getting commits from the server |
| **Pull request (PR)** | A request on GitHub to merge changes from one branch into another (on GitLab: **Merge Request**) |
| **HEAD** | A pointer to "where I am now" (usually the latest commit of the current branch) |

### The three places your changes go through

```mermaid
flowchart LR
    A["📝 Working directory<br/>(you edit files)"] -- "git add" --> B["📦 Staging area<br/>(waiting room)"]
    B -- "git commit" --> C["🗄️ Local repository<br/>(history)"]
    C -- "git push" --> D["☁️ GitHub<br/>(origin)"]
    D -- "git pull" --> A
```

Think of packing a parcel: you **edit** things on your desk → **`git add`** puts the chosen ones in a box → **`git commit`** seals and labels the box → **`git push`** sends it by courier to GitHub.

---

## 4. Your first repository - the daily workflow

### Create a repository
```bash
mkdir my-project
cd my-project
git init          # creates an empty Git repository (the .git folder)
```

### The cycle: change → add → commit
```bash
# 1. Create or change a file
echo "# My project" > README.md

# 2. Check what has changed (use this OFTEN!)
git status

# 3. Add changes to the staging area
git add README.md       # a specific file
git add .               # or all changes in the current folder

# 4. Commit the changes with a message
git commit -m "Add README file"
```

### Looking at history and changes
```bash
git log                       # full commit history
git log --oneline --graph     # short history with a branch graph
git diff                      # what I changed but haven't added yet
git diff --staged             # what is staged and will go into the commit
git show <hash>               # details of a specific commit
```

> 💡 `<hash>` is the commit's ID, e.g. `a1b2c3d` - you can see it in `git log --oneline`.

---

## 5. The `.gitignore` file

Not everything belongs in a repository! The `.gitignore` file (in the project's root folder) tells Git what **not to track**.

Example `.gitignore` for a Python project:
```gitignore
# Virtual environment and cache
venv/
.venv/
__pycache__/
*.pyc

# Jupyter checkpoints
.ipynb_checkpoints/

# Passwords and keys - NEVER commit them!
.env
*.key

# System and editor files
.DS_Store
Thumbs.db
.vscode/
.idea/
```

Ready-made templates for many languages: [github.com/github/gitignore](https://github.com/github/gitignore) (GitHub also offers them when you create a repository).

> ⚠️ If you accidentally push a password or API key to GitHub, **deleting the file is not enough** - it stays in the history. Immediately **revoke/change** that key or password.

---

## 6. Branches

A branch is like a **parallel version of your project** - you can experiment without breaking the working code on `main`. When the feature is ready, you merge the branch back.

```mermaid
gitGraph
    commit id: "start"
    commit id: "README"
    branch new-feature
    checkout new-feature
    commit id: "add login"
    commit id: "fix bug"
    checkout main
    commit id: "hotfix"
    merge new-feature
    commit id: "more work"
```

```bash
git branch                     # list branches (* = current)
git switch -c new-feature      # create a new branch and switch to it
git switch main                # switch to an existing branch
# (older syntax: git checkout -b new-feature / git checkout main)

# Merging: while on main, bring in the changes from new-feature
git switch main
git merge new-feature

git branch -d new-feature      # delete the branch when you no longer need it
```

> 💡 Commit your work before switching branches (or use `git stash`, see below) - otherwise Git may refuse to switch.

### `git stash` - a drawer for unfinished work
```bash
git stash          # put uncommitted changes aside
git switch main    # do something else...
git switch -       # go back to the previous branch
git stash pop      # bring your changes back
```

---

## 7. Merge conflicts and how to solve them

A conflict happens when **two people (or branches) changed the same line** of the same file and Git doesn't know which version is right. It's normal - don't panic! 🙂

Git marks the conflict in the file like this:
```text
<<<<<<< HEAD
print("Hello, world!")
=======
print("Hi there, world!")
>>>>>>> new-feature
```
- Between `<<<<<<< HEAD` and `=======` - your version (current branch).
- Between `=======` and `>>>>>>>` - the version from the branch being merged.

**How to solve it:**
1. Open the file (VS Code highlights conflicts and gives you *Accept Current / Incoming / Both* buttons).
2. Keep the correct version and **delete the markers** `<<<<<<<`, `=======`, `>>>>>>>`.
3. Save and commit:
```bash
git add file.py
git commit           # Git will suggest a message like "Merge branch ..."
```
Want to back out of the merge? `git merge --abort`.

> 💡 **Jupyter notebooks (`.ipynb`)** are JSON files and their conflicts are hard to solve by hand. Agree with your team not to edit the same notebook at the same time, and consider clearing outputs before committing (*Edit → Clear All Outputs*).

---

## 8. GitHub - the remote repository

### 8.1. Account and authentication
1. Create an account at [github.com](https://github.com).
2. Set up authentication from the terminal - **your normal account password does not work** with `git push`! The easiest options:
   - **Windows:** Git for Windows includes *Git Credential Manager* - on your first `push` a browser window opens to log in. ✅
   - **GitHub CLI:** install [cli.github.com](https://cli.github.com) and run `gh auth login`.
   - **SSH key** (for the ambitious):
     ```bash
     ssh-keygen -t ed25519 -C "your@email.com"
     # copy the contents of ~/.ssh/id_ed25519.pub
     # and paste it on GitHub: Settings → SSH and GPG keys → New SSH key
     ssh -T git@github.com     # test the connection
     ```

### 8.2. Pushing an existing project to GitHub
1. On GitHub click **New repository** → enter a name → **don't** tick "Add README" (you already have a local repo) → **Create repository**.
2. In the terminal, inside your project folder:
```bash
git remote add origin https://github.com/YOUR-LOGIN/my-project.git
git branch -M main
git push -u origin main      # -u remembers the link; afterwards plain "git push" is enough
```

### 8.3. Downloading an existing project (clone)
```bash
git clone https://github.com/LOGIN/project.git
cd project
```

### 8.4. Syncing
```bash
git pull        # download and merge changes from GitHub (do this before you start working!)
git push        # send your commits to GitHub
git fetch       # only download info about changes, without merging them into your files
git remote -v   # show which server the repo is connected to
```

> ⚠️ If `git push` is rejected (*rejected… fetch first*), GitHub has changes you don't have yet. Run `git pull`, solve any conflicts and try again. **Never use** `git push --force` on shared branches - you can wipe out other people's work!

---

## 9. Teamwork: pull requests

Golden rule: **don't work directly on `main`**. Every feature/fix = its own branch + a pull request.

### The workflow (GitHub Flow)
```mermaid
flowchart TD
    A["git pull on main"] --> B["git switch -c my-feature"]
    B --> C["changes + git add + git commit"]
    C --> D["git push -u origin my-feature"]
    D --> E["Pull request on GitHub"]
    E --> F{"Code review OK?"}
    F -- "changes requested" --> C
    F -- "yes" --> G["Merge into main ✅"]
    G --> H["git switch main && git pull"]
```

Step by step:
```bash
git switch main
git pull                                  # 1. up-to-date main
git switch -c add-login                   # 2. new branch
# ... work ...
git add .
git commit -m "Add login form"            # 3. commit(s)
git push -u origin add-login              # 4. push the branch
```
5. GitHub will show a yellow **Compare & pull request** banner → click it, describe your changes, pick *Reviewers* → **Create pull request**.
6. Teammates comment on the code (*Files changed* tab). Need fixes? Just make more commits and `git push` to the same branch - the PR updates automatically.
7. After approval: **Merge pull request** → **Delete branch**.
8. Locally:
```bash
git switch main
git pull
git branch -d add-login
```

### Adding collaborators
Repository owner: **Settings → Collaborators → Add people**. The invited person has to accept the invitation (e-mail or GitHub notification).

### Fork - when you don't have access to the repo
For other people's projects (e.g. open source) you click **Fork** - this creates your own copy of the repo on your account. You work on it and then open a pull request to the original.

### Other useful GitHub features
- **Issues** - a list of tasks and bug reports. Writing `Closes #12` in a PR description automatically closes issue #12 when the PR is merged.
- **README.md** - the repo's "business card", shown on the project's main page (written in Markdown, just like this file).
- **Projects** - a kanban board to plan your team's work.
- **Actions** - automation (e.g. run tests on every push).

---

## 10. Undoing things - "help, I broke it!"

| Situation | Command |
|---|---|
| Discard changes in a file (not added yet) | `git restore file.py` |
| I staged a file by mistake | `git restore --staged file.py` |
| Typo in the last commit message / forgot to add a file | `git add forgotten.py` → `git commit --amend` |
| Undo the last commit but **keep the changes** in files | `git reset --soft HEAD~1` |
| Undo a commit that **is already on GitHub** (safely) | `git revert <hash>` - creates a new commit that reverses it |
| See what the project looked like in the past | `git switch --detach <hash>` (go back: `git switch main`) |
| I lost commits after a reset 😱 | `git reflog` - shows the history of HEAD moves, find the hash there |

> ⚠️ **Dangerous commands** - they permanently delete unsaved work, use them consciously:
> - `git reset --hard` - deletes all uncommitted changes,
> - `git clean -fd` - deletes untracked files,
> - `git push --force` - overwrites history on the server.
>
> Rule: **don't rewrite history (`reset`, `--amend`) that is already pushed to a shared branch** - use `revert` instead.

---

## 11. Good practices

1. **Commit often and in small pieces** - one commit = one logical change.
2. **Write good commit messages** - in the imperative mood, specific:
   - ✅ `Add e-mail validation to the form`
   - ✅ `Fix division by zero in calculator`
   - ❌ `fixes`, `asdf`, `works!!!`, `final final v3`
3. **`git pull` before you start working**, `git push` when you finish.
4. **`git status` is your best friend** - check it before every `add` and `commit`.
5. **Don't commit** passwords, API keys, large binary files, `venv/` or `node_modules/` folders - use `.gitignore`.
6. **Don't work on `main`** in team projects - branch + pull request.
7. **Always add a `README.md`**: what the project is, how to run it, who the author is.

---

## 12. Command cheat sheet

| Command | What it does |
|---|---|
| `git init` | Creates a new repository in the current folder |
| `git clone <url>` | Downloads a repository from a server |
| `git status` | Shows file status (modified / staged / untracked) |
| `git add <file>` / `git add .` | Adds changes to the staging area |
| `git commit -m "message"` | Commits the staged changes |
| `git log --oneline --graph` | Commit history |
| `git diff` | Shows uncommitted changes |
| `git branch` | Lists branches |
| `git switch -c <name>` | Creates a new branch and switches to it |
| `git switch <name>` | Switches to a branch |
| `git merge <name>` | Merges a branch into the current one |
| `git remote add origin <url>` | Connects the local repo to GitHub |
| `git push` / `git push -u origin <branch>` | Sends commits to the server |
| `git pull` | Downloads and merges changes from the server |
| `git fetch` | Downloads info about changes without merging |
| `git stash` / `git stash pop` | Puts aside / brings back uncommitted changes |
| `git restore <file>` | Discards changes in a file |
| `git revert <hash>` | Safely undoes a commit with a new commit |
| `git reflog` | History of every move - your rescue for "lost" commits |

---

## 13. Exercises

### Exercise 1 - solo ⭐
1. Create a folder `git-exercises` and initialize a repository in it.
2. Add a `README.md` file with a short description and commit it.
3. Change the file two more times (two separate commits).
4. Show the history with `git log --oneline` and see the differences with `git diff HEAD~2`.
5. Add a `.gitignore` that ignores `*.tmp` files. Create `test.tmp` and check with `git status` that Git doesn't see it.

### Exercise 2 - branches and a conflict ⭐⭐
1. Create a branch `change-a` and edit the 1st line of `README.md` there. Commit.
2. Go back to `main` and change **the same** line differently. Commit.
3. Run `git merge change-a` - cause a conflict and solve it.
4. Look at the result with `git log --oneline --graph`.

### Exercise 3 - GitHub ⭐⭐
1. Create a repository on GitHub and push `git-exercises` to it.
2. Edit `README.md` directly on the GitHub website (pencil icon ✏️).
3. Get that change on your computer with `git pull`.

### Exercise 4 - teamwork (in pairs) ⭐⭐⭐
1. Person A creates a repo and adds person B as a *collaborator*.
2. Person B runs `git clone`, creates a branch, adds a file with their name, pushes the branch and opens a **pull request**.
3. Person A does a **code review** - leaves a comment asking for a change.
4. Person B fixes it and pushes. Person A approves and **merges**.
5. Both run `git pull` on `main` - now they have identical projects. 🎉

### Exercise 5 - practice in the browser
Complete the first levels of [Learn Git Branching](https://learngitbranching.js.org/?locale=pl) (the *Introduction Sequence*). It shows really well what happens with branches "under the hood".

---

*Good luck! And when something goes wrong - first `git status`, then calmly read what Git suggests. It really is trying to help.* 🙂
