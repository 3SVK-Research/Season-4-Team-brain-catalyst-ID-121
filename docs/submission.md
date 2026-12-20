# Manual GitHub Submission

The repository owner must perform GitHub operations. Do not share credentials or run push commands on behalf of the team.

From the repository directory:

```powershell
git init
git remote add origin https://github.com/3SVK-Research/Season-4-Team-brain-catalyst-ID-121.git
git branch --show-current
git status
git add .
git status
git diff --cached --stat
git commit -m "Add VaaniShield research prototype"
git push -u origin <confirmed-branch-name>
```

If `origin` already exists, use `git remote set-url origin <url>` rather than adding a duplicate. Confirm the existing branch with `git branch --show-current` or `git branch -a`; do not assume `main` or `master`.

Validation:

```powershell
python -m compileall -q src tests
python -m pytest -q
python -m src.run_experiment
```

Submission checklist:

- [ ] Official repository identity preserved
- [ ] Existing LICENSE reviewed and not overwritten unnecessarily
- [ ] Synthetic dataset limitations visible
- [ ] PENDING Adaption evidence not presented as executed
- [ ] Tests and experiment executed locally or in Colab
- [ ] Generated metrics reviewed
- [ ] Sensitive files and API keys excluded
