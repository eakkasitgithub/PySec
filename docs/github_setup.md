# Publish PySec to GitHub

1. Sign in to the GitHub account where you want this project.
2. Create a **new empty repository** named `PySec` (do not initialize it with a README, license, or `.gitignore`, because these files already exist locally).
3. From this directory, run:

```bash
git init -b main
git add .
git commit -m "Initial PySec Python security learning lab"
git remote add origin https://github.com/YOUR_GITHUB_USERNAME/PySec.git
git push -u origin main
```

4. Replace `YOUR_GITHUB_USERNAME` with your GitHub username.
5. Open the repository's **Actions** tab and confirm the CI workflow passes.

If the repository already exists, do not overwrite existing content. Clone it first and review its current state before copying these files.
