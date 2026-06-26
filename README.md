# Pull Request CI Quality Gate with Branch Protection

This project demonstrates a production-style pull request quality gate using Git, GitHub, GitHub Actions, pytest, black, ruff, and branch protection.

## Project Goal

The goal of this project is to prevent unsafe or low-quality code from entering the `main` branch.

The main idea is:

```text
Bad code should not enter main.