# Session 2 Practice CI/CD

This project trains a simple linear regression model from `training_data.csv`.
When the training data changes on `main`, GitHub Actions retrains the model,
pushes `linear_model.txt` to the `release` branch, and creates a GitHub release.

## Files

- `.github/workflows/ci-cd.yml`: CI/CD workflow for training and release publishing.
- `training_data.csv`: training data with years of experience and salary.
- `train_model.py`: trains the linear regression model and writes model outputs.
- `requirements.txt`: Python dependencies used locally and in GitHub Actions.

## Run Locally

```bash
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
python train_model.py
cat linear_model.txt
```

## Initialize the Release Branch

Run this once after pushing the project to a GitHub repository:

```bash
git checkout --orphan release
git rm -rf .
git commit --allow-empty -m "create empty release branch"
git push origin release
git checkout main
```

Then modify `training_data.csv`, commit the change to `main`, and push it to
trigger the workflow.
