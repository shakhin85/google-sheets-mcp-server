# Contributing to Google Sheets MCP Server

Thank you for your interest in contributing! This document provides guidelines for contributing to the project.

## Development Setup

1. **Clone the repository**
   ```bash
   git clone https://github.com/YOUR_USERNAME/google-sheets-mcp-server.git
   cd google-sheets-mcp-server
   ```

2. **Install dependencies**
   ```bash
   uv sync --extra dev
   ```

3. **Set up pre-commit hooks** (optional but recommended)
   ```bash
   uv run pre-commit install
   ```

## Development Workflow

### Running Tests

```bash
# Run all tests
uv run pytest

# Run with coverage
uv run pytest --cov=src/google_sheets_mcp --cov-report=html

# Run specific test file
uv run pytest tests/test_new_tools.py -v
```

### Code Quality

```bash
# Format code with ruff
uv run ruff format src/ tests/

# Lint code
uv run ruff check src/ tests/

# Fix linting issues automatically
uv run ruff check --fix src/ tests/

# Type checking
uv run mypy src/google_sheets_mcp
```

### Running the Server Locally

```bash
# Run the MCP server
uv run python main.py
```

## Pull Request Process

1. **Create a feature branch**
   ```bash
   git checkout -b feature/your-feature-name
   ```

2. **Make your changes**
   - Write tests for new functionality
   - Ensure all tests pass
   - Follow the existing code style
   - Add docstrings to new functions/classes

3. **Run the full test suite**
   ```bash
   uv run pytest
   uv run ruff check src/ tests/
   uv run mypy src/google_sheets_mcp
   ```

4. **Commit your changes**
   ```bash
   git add .
   git commit -m "feat: add your feature description"
   ```

   Follow [Conventional Commits](https://www.conventionalcommits.org/) format:
   - `feat:` - New feature
   - `fix:` - Bug fix
   - `docs:` - Documentation changes
   - `test:` - Test additions/changes
   - `refactor:` - Code refactoring
   - `chore:` - Maintenance tasks

5. **Push and create PR**
   ```bash
   git push origin feature/your-feature-name
   ```

   Then create a Pull Request on GitHub.

## CI/CD Pipeline

Our CI pipeline runs on every push and pull request:

### Test Job
- Tests on Python 3.11 and 3.12
- Tests on Ubuntu, Windows, and macOS
- Code coverage reporting

### Lint Job
- Ruff formatting and linting
- Import sorting validation
- Type checking with mypy

### Security Job
- Bandit security scan
- CodeQL analysis (weekly)

All checks must pass before a PR can be merged.

## Adding New Tools

When adding a new tool to the MCP server:

1. **Add tool definition** in `src/google_sheets_mcp/tools.py`
   - Add to `get_tools()` list
   - Add execution logic in `execute_tool()`

2. **Add TOON formatter** in `src/google_sheets_mcp/formatter.py`
   - Add `_format_<tool_name>()` method

3. **Write tests**
   - Add execution tests in `tests/test_new_tools.py`
   - Add formatter tests in `tests/test_formatters.py`

4. **Update documentation**
   - Add tool description to README.md
   - Include usage examples

## Code Style

- Line length: 100 characters
- Follow PEP 8 guidelines
- Use type hints where appropriate
- Write descriptive docstrings
- Keep functions focused and small

## Questions?

Feel free to open an issue for:
- Bug reports
- Feature requests
- Questions about the codebase
- Suggestions for improvements

Thank you for contributing! 🎉
