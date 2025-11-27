# Quick Git Push Guide

Run these commands in order:

## 1. Initialize Git (if not already done)
```bash
cd /Users/srikarsaikondepudi/Documents/log_analyzer
git init
```

## 2. Add all files
```bash
git add .
```

## 3. Create initial commit
```bash
git commit -m "Initial commit: Log Analyzer Terminal-Bench task"
```

## 4. Create repository on GitHub
- Go to https://github.com/new
- Create a new repository (e.g., "log_analyzer" or "terminal-bench-log-analyzer")
- **DO NOT** initialize with README, .gitignore, or license (we already have these)

## 5. Add remote and push
```bash
git remote add origin https://github.com/YOUR_USERNAME/YOUR_REPO_NAME.git
git branch -M main
git push -u origin main
```

Replace `YOUR_USERNAME` and `YOUR_REPO_NAME` with your actual GitHub username and repository name.

