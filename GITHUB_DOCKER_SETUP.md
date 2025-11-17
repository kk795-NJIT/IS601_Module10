# GitHub Actions & Docker Hub Configuration Guide

## Overview

This guide walks you through configuring GitHub Actions to automatically test your application and push Docker images to Docker Hub.

## Step-by-Step Setup

### Part 1: Docker Hub Account Setup

#### 1.1 Create Docker Hub Account (if needed)
1. Go to https://hub.docker.com
2. Sign up for a free account
3. Verify your email
4. Log in to Docker Hub

#### 1.2 Create Repository
1. Click "Create Repository"
2. Repository name: `secure-fastapi-app`
3. Description: "Secure FastAPI user management application"
4. Visibility: Choose Public or Private
5. Click "Create"

#### 1.3 Generate Personal Access Token
1. Click on your profile icon (top right)
2. Select "Account Settings"
3. Click "Security" in left sidebar
4. Click "New Access Token"
5. Token name: `github-actions`
6. Permissions: Check "Read & Write"
7. Click "Generate"
8. **Copy the token** (you won't see it again)

**Keep this token secure!** You'll need it in the next step.

---

### Part 2: GitHub Repository Setup

#### 2.1 Create GitHub Repository
1. Go to https://github.com/new
2. Repository name: `IS601_Module10`
3. Description: "Secure FastAPI application with CI/CD"
4. Visibility: Public (for assignment)
5. Click "Create repository"

#### 2.2 Add GitHub Secrets

**Navigate to Secrets:**
1. Go to your GitHub repository
2. Click "Settings" (top right)
3. Click "Secrets and variables" → "Actions" (left sidebar)

**Add DOCKER_HUB_USERNAME:**
1. Click "New repository secret"
2. Name: `DOCKER_HUB_USERNAME`
3. Value: Your Docker Hub username
4. Click "Add secret"

**Add DOCKER_HUB_PASSWORD:**
1. Click "New repository secret"
2. Name: `DOCKER_HUB_PASSWORD`
3. Value: Paste the access token from step 1.3
4. Click "Add secret"

**Verify:**
You should now see both secrets in the list:
- ✓ DOCKER_HUB_USERNAME
- ✓ DOCKER_HUB_PASSWORD

#### 2.3 Upload Project Files

From your local repository:
```bash
cd /Users/krkaushikkumar/Desktop/IS601_Module10

# Add remote repository
git remote add origin https://github.com/<your-username>/IS601_Module10.git

# Push to GitHub
git branch -M main
git push -u origin main
```

---

### Part 3: Verify CI/CD Pipeline

#### 3.1 Trigger Initial Workflow
1. Go to your GitHub repository
2. Click "Actions" tab
3. You should see the "CI/CD Pipeline" workflow
4. If not running, make a commit to trigger it:
   ```bash
   cd /Users/krkaushikkumar/Desktop/IS601_Module10
   echo "# CI/CD Pipeline Active" >> .github/workflows/ci-cd.yml
   git add .
   git commit -m "Trigger CI/CD pipeline"
   git push
   ```

#### 3.2 Monitor Workflow Execution
1. Click on the running workflow
2. Watch the "test" job:
   - ✓ Checks out code
   - ✓ Sets up Python
   - ✓ Installs dependencies
   - ✓ Runs unit tests
   - ✓ Runs integration tests
   - ✓ Generates coverage

#### 3.3 Verify Docker Image Push
1. After workflow completes successfully, check Docker Hub
2. Go to https://hub.docker.com/repositories
3. Your image should appear: `<username>/secure-fastapi-app`
4. Click on repository
5. You should see image tags like:
   - `latest`
   - `main-{commit-sha}`

---

## Workflow Configuration Details

### CI/CD Workflow (.github/workflows/ci-cd.yml)

**Test Job** (runs on all pushes):
- Python 3.11 environment
- PostgreSQL 15 service container
- Installs dependencies
- Runs 29 unit tests
- Runs 20 integration tests
- Generates coverage report
- Uploads to Codecov (optional)

**Build & Push Job** (runs only on main branch after successful tests):
- Docker Buildx setup for optimization
- Authenticates with Docker Hub
- Builds Docker image
- Pushes with semantic tags
- Caches layers for faster rebuilds

### Trigger Events

Workflow runs on:
- Push to `main` branch
- Push to `develop` branch
- Pull requests to `main` branch
- Pull requests to `develop` branch

### Environment Variables in Workflow

```yaml
REGISTRY: docker.io
IMAGE_NAME: ${{ secrets.DOCKER_HUB_USERNAME }}/secure-fastapi-app
```

Docker Hub username from secrets is automatically inserted.

---

## Testing the Pipeline Locally

### Simulate GitHub Actions Locally

#### Option 1: Docker (Act Tool)

Install `act` to run GitHub Actions locally:
```bash
# Install act (macOS)
brew install act

# Run workflow
cd /Users/krkaushikkumar/Desktop/IS601_Module10
act -j test

# Run specific job
act -j build-and-push
```

#### Option 2: Manual Testing

```bash
# Install test requirements
pip install -r requirements.txt

# Run tests
pytest tests/test_security.py -v
pytest tests/test_schemas.py -v
pytest tests/test_integration.py -v

# Build Docker image locally
docker build -t secure-fastapi-app:latest .

# Test Docker image
docker run -p 8000:8000 \
  -e DATABASE_URL=postgresql://user:password@host:5432/secure_app \
  secure-fastapi-app:latest
```

---

## Troubleshooting

### Problem: Workflow Shows Failed Tests

**Check logs:**
1. Go to GitHub Actions
2. Click on failed workflow run
3. Click on "test" job
4. Scroll through logs to find error

**Common causes:**
- Database not ready (increase health check timeout)
- Python dependency conflict
- Test environment not configured

**Solution:**
```bash
# Verify tests pass locally first
pytest -v

# Check Python version
python --version  # Should be 3.9+

# Verify PostgreSQL
psql --version
```

### Problem: Docker Image Won't Push

**Check Docker Hub authentication:**
1. Verify secrets are set correctly
   - Settings → Secrets → Check DOCKER_HUB_USERNAME, DOCKER_HUB_PASSWORD
2. Ensure personal access token is valid
   - Docker Hub → Security → Verify token not expired

**Solution:**
```bash
# Generate new token if expired
# Re-add secret with new token
```

### Problem: Integration Tests Timeout

**Issue:** PostgreSQL service takes too long to start

**Solution in workflow:**
```yaml
# Increase health check retries
--health-retries 10  # Default is 5
```

### Problem: Secrets Not Found in Workflow

**Error:** `Context access might be invalid: DOCKER_HUB_USERNAME`

**Solutions:**
1. Check secret names are EXACTLY correct (case-sensitive)
2. Verify secrets are added to main branch settings
3. Secrets must be added BEFORE workflow runs
4. Re-run failed workflow with fresh attempt

---

## Advanced Configuration

### Conditional Deployment

Deploy only on version tags:
```yaml
if: startsWith(github.ref, 'refs/tags/v')
```

### Multi-Platform Builds

Build for multiple architectures:
```yaml
platforms: linux/amd64,linux/arm64,linux/arm/v7
```

### Slack Notifications

Add workflow status notifications:
```yaml
- name: Notify Slack
  if: always()
  uses: slackapi/slack-github-action@v1
```

### Automatic Release Creation

Create GitHub Release with test results:
```yaml
- name: Create Release
  uses: actions/create-release@v1
```

---

## Monitoring & Maintenance

### Weekly Tasks
- [ ] Check workflow runs for failures
- [ ] Monitor Docker Hub image growth
- [ ] Review test coverage trends

### Monthly Tasks
- [ ] Update dependencies
- [ ] Clean up old Docker images
- [ ] Review security alerts

### Quarterly Tasks
- [ ] Update Python version
- [ ] Audit database security
- [ ] Performance optimization

---

## Success Verification Checklist

After setup, verify:
- [ ] GitHub repository created
- [ ] Project files pushed to GitHub
- [ ] Secrets configured (DOCKER_HUB_USERNAME, DOCKER_HUB_PASSWORD)
- [ ] Workflow triggered on push
- [ ] Unit tests passing (29 tests)
- [ ] Integration tests passing (20 tests)
- [ ] Docker image built successfully
- [ ] Image pushed to Docker Hub
- [ ] Image appears in Docker Hub repository
- [ ] Can pull image: `docker pull <username>/secure-fastapi-app`
- [ ] Container runs successfully

---

## Next Steps

### Immediate
1. Push project to GitHub
2. Configure secrets
3. Verify first workflow run

### Short-term
1. Add badges to README
2. Set up branch protection rules
3. Configure automatic dependency updates

### Long-term
1. Add more test environments
2. Implement staging deployment
3. Add performance testing
4. Integrate security scanning

---

## Useful Commands

### GitHub CLI Commands
```bash
# Create repository
gh repo create IS601_Module10 --public

# Add secret
gh secret set DOCKER_HUB_USERNAME

# View workflow status
gh run list

# View workflow logs
gh run view <run-id>
```

### Docker Hub Commands
```bash
# Login
docker login

# Pull image
docker pull <username>/secure-fastapi-app

# Push image
docker push <username>/secure-fastapi-app:tag

# List images
docker image ls
```

---

## Support & Resources

- GitHub Actions Docs: https://docs.github.com/en/actions
- Docker Hub Docs: https://docs.docker.com/docker-hub/
- GitHub Secrets: https://docs.github.com/en/actions/security-guides/using-secrets-in-github-actions
- FastAPI Deployment: https://fastapi.tiangolo.com/deployment/

---

## Screenshots for Assignment

### GitHub Actions Success
Screenshot location: Settings → Actions → CI/CD Pipeline
Shows:
- ✓ All tests passing
- ✓ Build successful
- ✓ Docker image pushed

### Docker Hub Repository
Screenshot showing:
- Repository name: `<username>/secure-fastapi-app`
- Latest image tag
- Image pushed timestamp
- Image size and layers

---

**Verification Complete!** Your CI/CD pipeline is now fully automated and ready for deployment.

For issues, refer to the Troubleshooting section or consult the learning resources above.
