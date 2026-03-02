# AI Copilot Instructions - Database Project

## Project Overview
A Flask-based web application skeleton intended for database integration. Currently: minimal Flask app with debug mode enabled running on `localhost:5000`.

## Architecture

### Current Structure
- **app.py**: Single entry point with Flask app initialization and root route
- **.venv/**: Python virtual environment (Flask already installed via pip)

### Intended Expansion
This project will grow to include:
- Database models and ORM integration (recommend SQLAlchemy)
- API endpoints for CRUD operations
- Request validation and error handling middleware
- Authentication/authorization layer

## Development Workflow

### Setup
```bash
# Activate virtual environment
.venv\Scripts\activate  # Windows
source .venv/bin/activate  # Linux/Mac

# Run application
python app.py
```

### Adding Features
When extending this codebase:

1. **Database Models**: Create `models/` directory with SQLAlchemy ORM definitions
2. **API Routes**: Organize endpoints by resource in `routes/` or `blueprints/` directory
3. **Configuration**: Move database URI and secrets to `config.py` (use environment variables in production)
4. **Error Handling**: Wrap database operations with try-except and return appropriate HTTP status codes

## Code Patterns

### Flask Structure
- Use **blueprints** when routes exceed 20+ endpoints to maintain modularity
- Keep route handlers thin; move business logic to separate service/repository modules
- All routes must return JSON with explicit status codes (200, 201, 400, 404, 500, etc.)

### Database Integration
- Use SQLAlchemy ORM for database abstraction (avoid raw SQL when possible)
- Define models in `models/` directory with clear relationships and constraints
- Implement a repository pattern for database access (isolates ORM from business logic)

## Key Files
- [app.py](app.py): Entry point and Flask configuration
- [.venv/](.venv/): Virtual environment with Flask dependency

## Testing & Debugging
- Run with `python app.py` in debug mode for development
- Implement unit tests in `tests/` directory as complexity grows
- Use `FLASK_ENV=development` to enable auto-reload and debugger

## Important Notes
- **Debug mode is ON**: Disable in production (`app.run(debug=False)`)
- **No database yet**: Configure database connection before adding models
- **CORS**: Add `flask-cors` when frontend integration is needed
