# Quick Start Guide

## Local Setup & Testing

### Prerequisites
- Python 3.9+
- PostgreSQL 12+ (or Docker)
- pip and git

### Quick Start (5 minutes)

#### Step 1: Clone and Setup Environment
```bash
cd /Users/krkaushikkumar/Desktop/IS601_Module10

# Create virtual environment
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate

# Install dependencies
pip install -r requirements.txt
```

#### Step 2: Configure Database
```bash
# Copy environment template
cp .env.example .env

# Edit .env with your database settings (or use defaults)
# Defaults assume PostgreSQL running on localhost:5432
```

#### Step 3: Create Databases
```bash
# Create PostgreSQL databases
createdb secure_app
createdb secure_app_test

# Or if using PostgreSQL CLI:
# psql -U postgres
# CREATE DATABASE secure_app;
# CREATE DATABASE secure_app_test;
# \q
```

#### Step 4: Run Tests
```bash
# Run all tests
pytest -v

# Run specific test file
pytest tests/test_security.py -v
pytest tests/test_schemas.py -v
pytest tests/test_integration.py -v

# Run with coverage
pip install pytest-cov
pytest --cov=app --cov-report=html
# Open htmlcov/index.html in browser
```

#### Step 5: Run Application
```bash
# Start FastAPI application
uvicorn app.main:app --reload

# Application runs at: http://localhost:8000
# API docs at: http://localhost:8000/docs
```

---

## Docker Setup (3 minutes)

### Quick Start with Docker
```bash
cd /Users/krkaushikkumar/Desktop/IS601_Module10

# Start all services
docker-compose up --build

# Application: http://localhost:8000
# Database: localhost:5432
# Docs: http://localhost:8000/docs
```

### Stop Services
```bash
docker-compose down

# Clean up volumes
docker-compose down -v
```

---

## Testing Commands

### Unit Tests Only
```bash
# All unit tests
pytest tests/test_security.py tests/test_schemas.py -v

# Specific test
pytest tests/test_security.py::TestPasswordHashing::test_hash_password_returns_string -v

# Watch mode
pytest-watch tests/
```

### Integration Tests
```bash
# All integration tests
pytest tests/test_integration.py -v

# Specific integration test
pytest tests/test_integration.py::TestUserCreation::test_create_user_success -v
```

### Coverage Analysis
```bash
# Generate coverage report
pytest --cov=app --cov-report=html

# View in browser
open htmlcov/index.html
```

---

## API Testing

### Using FastAPI Docs (Interactive)
1. Start application: `uvicorn app.main:app --reload`
2. Open: http://localhost:8000/docs
3. Try it out directly in the Swagger UI

### Using curl
```bash
# Create user
curl -X POST "http://localhost:8000/users" \
  -H "Content-Type: application/json" \
  -d '{
    "username": "testuser",
    "email": "test@example.com",
    "password": "testpass123"
  }'

# List users
curl "http://localhost:8000/users"

# Get specific user (replace UUID)
curl "http://localhost:8000/users/{user_id}"

# Verify password
curl -X POST "http://localhost:8000/verify-password?username=testuser&password=testpass123"
```

### Using Python requests
```python
import requests

BASE_URL = "http://localhost:8000"

# Create user
user_data = {
    "username": "testuser",
    "email": "test@example.com",
    "password": "testpass123"
}
response = requests.post(f"{BASE_URL}/users", json=user_data)
print(response.json())

# List users
response = requests.get(f"{BASE_URL}/users")
print(response.json())
```

---

## Debugging

### View Application Logs
```bash
# With uvicorn
uvicorn app.main:app --reload --log-level debug

# With Docker
docker-compose logs -f app
docker-compose logs -f db
```

### Database Connection Test
```bash
# Test PostgreSQL connection
psql postgresql://user:password@localhost:5432/secure_app

# Run a query
SELECT * FROM users;
```

### Reset Database
```bash
# Drop and recreate
dropdb secure_app
createdb secure_app

# With Docker
docker-compose down -v  # Remove volumes
docker-compose up       # Recreate
```

---

## Common Issues & Solutions

### Issue: "Database connection refused"
```bash
# Solution 1: Check PostgreSQL is running
psql --version

# Solution 2: Check connection string in .env
cat .env

# Solution 3: Use Docker
docker-compose up
```

### Issue: "Port 8000 already in use"
```bash
# Find process using port
lsof -i :8000

# Kill process
kill -9 <PID>

# Or use different port
uvicorn app.main:app --port 8001
```

### Issue: "Module not found"
```bash
# Activate virtual environment
source venv/bin/activate

# Reinstall dependencies
pip install -r requirements.txt
```

### Issue: "Tests fail with timeout"
```bash
# Ensure test database is running
psql postgresql://user:password@localhost:5433/secure_app_test

# Or with Docker
docker-compose --profile test up -d test_db
```

---

## Development Workflow

### Making Changes
1. Create feature branch: `git checkout -b feature/my-feature`
2. Make changes
3. Run tests: `pytest -v`
4. Commit: `git add . && git commit -m "Description"`
5. Push: `git push origin feature/my-feature`

### Code Quality
```bash
# Format code (install black first)
pip install black
black app/ tests/

# Lint code (install flake8)
pip install flake8
flake8 app/ tests/
```

---

## Deployment Checklist

Before pushing to production:
- [ ] All 49 tests passing locally
- [ ] Code formatted and linted
- [ ] Environment variables configured
- [ ] Database migrations applied
- [ ] Docker image builds successfully
- [ ] GitHub Actions workflow configured
- [ ] Docker Hub secrets added
- [ ] README reviewed and updated

---

## Next Steps

1. **Read the documentation**
   - README.md: Complete project documentation
   - REFLECTION.md: Development insights
   - PROJECT_SUMMARY.md: Implementation details

2. **Explore the code**
   - app/main.py: FastAPI endpoints
   - app/security.py: Password hashing
   - tests/: Test suite

3. **Deploy to Docker Hub**
   - Configure GitHub Secrets
   - Push to main branch
   - Verify image in Docker Hub

4. **Future enhancements**
   - Add JWT authentication
   - Implement role-based access
   - Add email verification
   - Set up monitoring/logging

---

## Support Resources

- FastAPI docs: https://fastapi.tiangolo.com/
- SQLAlchemy docs: https://docs.sqlalchemy.org/
- Pydantic docs: https://docs.pydantic.dev/
- bcrypt docs: https://github.com/pyca/bcrypt
- Docker docs: https://docs.docker.com/
- GitHub Actions: https://docs.github.com/en/actions

---

**For questions or issues, consult:**
- README.md (full documentation)
- REFLECTION.md (design decisions)
- PROJECT_SUMMARY.md (implementation details)
