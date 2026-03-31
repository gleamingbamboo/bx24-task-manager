# bx24-task-manager

A Python application for retrieving and displaying Bitrix24 tasks grouped by stages.

## Features

- Fetches task stages from Bitrix24
- Retrieves tasks for each stage with pagination
- Displays task information including tags
- Enterprise-grade architecture with proper logging and error handling
- Environment-based configuration for security
- Modular design with separation of concerns

## Requirements

- Python 3.9+
- [uv](https://github.com/astral-sh/uv) package manager

## Installation

1. Clone the repository
2. Install dependencies:
   ```bash
   uv sync
   ```

## Configuration

1. Copy `.env.example` to `.env`:
   ```bash
   cp .env.example .env
   ```
2. Edit `.env` with your Bitrix24 credentials:
   ```
   BX24_URL=your_bitrix24_webhook_url
   BX24_GROUP_ID=your_group_id
   ```

## Usage

```bash
uv run python main.py
```

Or to run the FastAPI server:

```bash
uv run python app.py
```

## Project Structure

- `main.py` - CLI application entry point
- `app.py` - FastAPI server entry point
- `bx24_task_manager/` - Main package
  - `api.py` - FastAPI endpoints
  - `cli.py` - CLI interface
  - `config.py` - Configuration management
  - `bitrix24_client.py` - Bitrix24 API client
- `.env` - Environment variables (gitignored)
- `.env.example` - Template for environment variables
- `pyproject.toml` - Project dependencies
- `README.md` - This file

## Security Note

Never commit your `.env` file to version control. It contains sensitive credentials.

## License

MIT