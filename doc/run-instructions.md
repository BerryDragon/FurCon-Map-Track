# Run Instructions - Con-Map-Track

## Prerequisites

- **Python**: 3.12.0
- **OS**: Windows 10/11 (tested) 

## Setup

### 1. Clone the Repository
```bash
git clone https://github.com/COP4504/course-project-BerryDragon.git
cd course-project-BerryDragon
```

### 2. Create Virtual Environment
```bash
python -m venv venv312
```

### 3. Activate Virtual Environment

**Windows:**
```bash
venv312\Scripts\activate
```
### 4. Install Dependencies
```bash
pip install -r requirements.txt
```

**Required packages:**
- fastapi==0.124.0
- uvicorn==0.38.0
- pytest==7.4.3
- geopy>=2.4.0

### 5. Initialize Database
```bash
python -m app.database
```

This creates `data/conventions.db` with 25 seeded conventions. (or 100 if I make these last minute changes)

## Running the Application

### Start the Server
```bash
uvicorn app.main:app --reload
```

**Output should show:**
```
INFO:     Uvicorn running on http://127.0.0.1:8000
INFO:     Application startup complete.
```

### Access the Application

Open your browser to:
- **Main App**: http://127.0.0.1:8000
- **API Docs**: http://127.0.0.1:8000/docs (CRUD ADDED REQ-7, you can “Try it out”)
- **Health Check**: http://127.0.0.1:8000/health

## Testing

### Run All Tests
```bash
python -m pytest -v
```

### Run Specific Tests
```bash
# API tests only
python -m pytest tests/test_api.py -v

# With coverage
python -m pytest --cov=app tests/
```
## Common Issues

### Issue: "Module not found"
**Solution:** Make sure virtual environment is activated
```bash
venv312\Scripts\activate
```

### Issue: "Database is locked"
**Solution:** Close any open SQLite connections you have going before trying mine
```bash
# Stop the server (Ctrl+C)
# Delete conventions.db
# Re-run: python -m app.database
```

### Issue: "Port 8000 already in use"
**Solution:** Use a different port
```bash
uvicorn app.main:app --reload --port 8001
```

### Issue: "Location not found" when searching
**Solution:** Use "City, State" format 

## Development

### Hot Reload

The `--reload` flag enables auto-restart when code changes:
```bash
uvicorn app.main:app --reload
```

### Debugging

Add breakpoints in VS Code or use:
```python
import pdb; pdb.set_trace()
```

### Check Logs
```bash
# View action logs
cat logs/actions.log

# Or on Windows
type logs\actions.log
```

## Deployment Notes

**This app is designed to run locally only. Although there are plans to use web scraping and launch this site online** 

## Support

For questions or issues:
- Check `docs/user-guide.md` for help getting it running
- Review `docs/test-summary.md` for test coverage
