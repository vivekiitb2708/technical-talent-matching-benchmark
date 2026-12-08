# Publish to GitHub and GitHub Pages

## 1. Create a repository

Recommended name: `technical-talent-matching-benchmark`.

Suggested description: Evidence-aware technical job recommendation benchmark: synthetic developer profiles, skill-gap auditing, ranking metrics, reproducible tests and interactive dashboard.

Suggested topics: `ai-evaluation`, `recommendation-systems`, `ranking-metrics`, `python`, `synthetic-data`, `benchmark`, `technical-recruitment`, `github-pages`.

Create an empty public GitHub repository under your own account. Extract the ZIP, then open the project folder (the directory containing README.md). Do not commit the ZIP itself.

## 2. Upload

For the browser method, use Add file → Upload files and upload the contents of the extracted project directory, keeping the folders and `.github/workflows/ci.yml`. Hidden files may be omitted by some file pickers; verify `.github` and `.gitignore` are present. Git is the reliable method:

```bash
git init
git add .
git commit -m "Add technical talent matching evaluation benchmark"
git branch -M main
git remote add origin https://github.com/vivekiitb2708/technical-talent-matching-benchmark.git
git push -u origin main
```

Authenticate to your own GitHub account when prompted. If the remote already has commits, do not force-push; clone it or reconcile changes first. Review the project before publishing. No license was selected on your behalf; choose a license if you want to permit reuse.

## 3. Enable website

Repository → Settings → Pages → Build and deployment → Source: Deploy from a branch → Branch: main → Folder: /docs → Save.

Expected site after a successful deployment:

`https://vivekiitb2708.github.io/technical-talent-matching-benchmark/`

This URL is a proposed destination, not a verified live link. Check the Pages deployment and the actual site. GitHub Actions CI is included but has not run on GitHub yet. It tests Python 3.10 and 3.12 across Ubuntu and Windows; local tests used the available Python interpreter. Add the workflow badge only after confirming the workflow exists:

```markdown
[![Benchmark CI](https://github.com/vivekiitb2708/technical-talent-matching-benchmark/actions/workflows/ci.yml/badge.svg)](https://github.com/vivekiitb2708/technical-talent-matching-benchmark/actions/workflows/ci.yml)
```

## 4. Add to your portfolio and pin

Pin the repository from your GitHub profile. Generate screenshots using the optional browser smoke test and include the repository link and the verified Pages URL in the portfolio project card. Review `PORTFOLIO_NOTES.md` for suggested wording. The existing portfolio site is not modified by this package.
