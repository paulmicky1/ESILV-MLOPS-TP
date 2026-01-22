# GitHub Actions Workflows

This directory contains all CI/CD workflows for the Titanic ML project.

## Workflows

### `ci.yml` - Main CI Pipeline
- Runs on: push, pull_request to main branches
- Jobs: Test, Lint, Type Check, Build, CI Status
- Features: Multi-version testing, coverage reporting, artifact uploads

### `docker.yml` - Docker Build and Test
- Runs on: Changes to Docker files, manual dispatch
- Jobs: Docker Build, Docker Compose Test, Security Scan
- Features: Multi-stage builds, compose testing, vulnerability scanning

### `security.yml` - Security Scanning
- Runs on: push, pull_request, weekly schedule
- Jobs: Dependency Scan, Code Scan, Bandit Scan
- Features: Vulnerability detection, CodeQL analysis, security linting

### `release.yml` - Release and Publishing
- Runs on: Tag pushes (v*.*.*), manual dispatch
- Jobs: Create Release, Build and Push, Publish Package
- Features: Automated releases, Docker image publishing, PyPI publishing

### `pr-checks.yml` - Pull Request Validation
- Runs on: pull_request opened/synchronized
- Jobs: PR Validation, Code Quality
- Features: PR title validation, large file detection, secret scanning

### `dependabot.yml` - Dependabot Auto-merge
- Runs on: Dependabot pull requests
- Jobs: Auto-merge
- Features: Automatic dependency update merging

## Configuration

### Dependabot
See `.github/dependabot.yml` for dependency update configuration.

### Secrets Required

For full functionality, configure these secrets:

- `PYPI_API_TOKEN`: For publishing to PyPI (optional)
- `SAFETY_API_KEY`: For Safety vulnerability scanning (optional)
- `CODECOV_TOKEN`: For Codecov coverage reporting (optional)

## Workflow Status

View all workflow runs at: `https://github.com/USERNAME/REPO/actions`

## Documentation

For detailed information, see [TP8 CI/CD Guide](../docs/TP8_CI_CD_Guide.md).

