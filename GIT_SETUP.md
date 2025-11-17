# Git Repository Setup Guide

## Your project is now ready to push to GitHub!

### Step 1: Create a GitHub Repository

1. Go to [GitHub.com](https://github.com) and sign in
2. Click the **"+"** icon in the top right corner
3. Select **"New repository"**
4. Name your repository (e.g., `electricity-consumption-prediction`)
5. **DO NOT** initialize with README, .gitignore, or license (we already have these)
6. Click **"Create repository"**

### Step 2: Connect Your Local Repository to GitHub

After creating the repository, GitHub will show you commands. Use these:

**Option A: If you haven't pushed anything yet (recommended)**

```bash
git remote add origin https://github.com/YOUR_USERNAME/YOUR_REPO_NAME.git
git branch -M main
git push -u origin main
```

**Option B: If you want to use SSH (if you have SSH keys set up)**

```bash
git remote add origin git@github.com:YOUR_USERNAME/YOUR_REPO_NAME.git
git branch -M main
git push -u origin main
```

Replace:
- `YOUR_USERNAME` with your GitHub username
- `YOUR_REPO_NAME` with your repository name

### Step 3: Verify the Push

1. Go to your GitHub repository page
2. You should see all your files there
3. The README.md will be displayed on the repository homepage

## Quick Commands Reference

### Check current status
```bash
git status
```

### Add all changes
```bash
git add .
```

### Commit changes
```bash
git commit -m "Your commit message"
```

### Push to GitHub
```bash
git push
```

### Pull latest changes
```bash
git pull
```

### View remote repositories
```bash
git remote -v
```

## What's Included in the Repository

✅ All Python source files
✅ HTML templates
✅ CSS and JavaScript files
✅ Documentation (README, QUICKSTART, TROUBLESHOOTING)
✅ Requirements file
✅ Helper scripts
✅ .gitignore (excludes large files like models and data)

## What's NOT Included (by design)

❌ Trained model files (*.pkl) - too large, users will train their own
❌ CSV data files - users will provide their own data
❌ Python cache files (__pycache__)
❌ Virtual environment files

## Troubleshooting

### "Repository not found" error
- Check that the repository name is correct
- Verify you have access to the repository
- Make sure you're using the correct URL

### "Permission denied" error
- You may need to authenticate with GitHub
- Use GitHub CLI: `gh auth login`
- Or set up SSH keys

### "Branch 'main' does not exist"
- Your local branch might be called 'master'
- Use: `git branch -M main` to rename it
- Or use: `git push -u origin master` if you want to keep 'master'

### Need to update the remote URL?
```bash
git remote set-url origin https://github.com/YOUR_USERNAME/YOUR_REPO_NAME.git
```

## Next Steps After Pushing

1. **Add a description** to your GitHub repository
2. **Add topics/tags** like: `machine-learning`, `flask`, `python`, `electricity-prediction`
3. **Create a release** if you want to version your project
4. **Enable GitHub Pages** if you want to host the website (requires additional setup)

## Making Future Updates

Whenever you make changes:

```bash
git add .
git commit -m "Description of changes"
git push
```

That's it! Your project is now on GitHub! 🎉

