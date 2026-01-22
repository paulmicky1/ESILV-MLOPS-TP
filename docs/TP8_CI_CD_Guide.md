# TP8: Continuous Integration (CI) with GitHub Actions

## Overview

This guide explains the comprehensive CI/CD setup using GitHub Actions for the Titanic ML project.

## Table of Contents

1. [CI/CD Workflows](#cicd-workflows)
2. [Workflow Details](#workflow-details)
3. [Status Badges](#status-badges)
4. [Best Practices](#best-practices)
5. [Troubleshooting](#troubleshooting)

## CI/CD Workflows

### Main CI Workflow (`ci.yml`)

Runs on every push and pull request to main branches.

**Jobs:**
- **Test**: Runs tests on Python 3.11 and 3.12
- **Lint**: Checks code formatting and style
- **Type Check**: Validates type hints
- **Build**: Builds the Python package
- **CI Status**: Aggregates all check results

**Features:**
- Matrix testing across Python versions
- Coverage reporting with Codecov
- Test result artifacts
- JUnit XML reports

### Docker Workflow (`docker.yml`)

Builds and tests Docker images.

**Jobs:**
- **Docker Build**: Builds development and production images
- **Docker Compose Test**: Tests docker-compose configuration
- **Docker Security Scan**: Scans for vulnerabilities

**Triggers:**
- Changes to Docker-related files
- Manual workflow dispatch

### Security Workflow (`security.yml`)

Scans for security vulnerabilities.

**Jobs:**
- **Dependency Scan**: Checks Python dependencies
- **Code Scan**: CodeQL analysis
- **Bandit Scan**: Python security linter

**Schedule:** Weekly on Sundays

### Release Workflow (`release.yml`)

Handles releases and publishing.

**Jobs:**
- **Create Release**: Creates GitHub release
- **Build and Push**: Builds and pushes Docker image
- **Publish Package**: Publishes to PyPI

**Triggers:**
- Tag pushes (v*.*.*)
- Manual workflow dispatch

### PR Checks Workflow (`pr-checks.yml`)

Validates pull requests.

**Jobs:**
- **PR Validation**: Checks PR title format, large files, secrets
- **Code Quality**: Checks complexity and TODO comments

## Workflow Details

### Test Job

```yaml
- Runs unit and integration tests
- Generates coverage reports
- Uploads artifacts
- Supports multiple Python versions
```

### Lint Job

```yaml
- Black formatting check
- Ruff linting
- MyPy type checking
- Pylint error checking
```

### Docker Build

```yaml
- Builds development and production images
- Uses Docker Buildx with caching
- Tests image functionality
```

### Security Scanning

```yaml
- Dependency vulnerability scanning
- CodeQL security analysis
- Bandit security linting
```

## Status Badges

Add these badges to your README.md:

```markdown
![CI](https://github.com/USERNAME/REPO/workflows/CI/badge.svg)
![Docker](https://github.com/USERNAME/REPO/workflows/Docker%20Build%20and%20Test/badge.svg)
![Security](https://github.com/USERNAME/REPO/workflows/Security%20Scan/badge.svg)
![Coverage](https://codecov.io/gh/USERNAME/REPO/branch/main/graph/badge.svg)
```

## Best Practices

### 1. Workflow Organization

- Separate workflows by purpose
- Use matrix strategies for multiple versions
- Enable caching for faster builds

### 2. Security

- Never commit secrets
- Use GitHub Secrets for sensitive data
- Enable security scanning
- Review dependency updates

### 3. Testing

- Run tests on multiple Python versions
- Include unit and integration tests
- Set coverage thresholds
- Upload test artifacts

### 4. Docker

- Use multi-stage builds
- Enable BuildKit caching
- Scan images for vulnerabilities
- Test docker-compose configurations

### 5. Releases

- Use semantic versioning
- Automate release creation
- Publish to package registries
- Tag Docker images properly

## Troubleshooting

### Workflow Fails

1. Check workflow logs in Actions tab
2. Verify Python version compatibility
3. Check dependency installation
4. Review test failures

### Docker Build Fails

1. Verify Dockerfile syntax
2. Check base image availability
3. Review build context
4. Test locally first

### Security Scan Issues

1. Review vulnerability reports
2. Update dependencies
3. Check false positives
4. Review code suggestions

### Coverage Issues

1. Verify coverage threshold
2. Check test execution
3. Review coverage reports
4. Update coverage configuration

## Workflow Status

View workflow status at:
- `https://github.com/USERNAME/REPO/actions`

## Additional Resources

- [GitHub Actions Documentation](https://docs.github.com/en/actions)
- [GitHub Actions Workflow Syntax](https://docs.github.com/en/actions/reference/workflow-syntax-for-github-actions)
- [Docker GitHub Actions](https://docs.docker.com/ci-cd/github-actions/)
- [CodeQL Documentation](https://codeql.github.com/docs/)

