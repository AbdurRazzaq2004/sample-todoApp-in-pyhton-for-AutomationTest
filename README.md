# Todo App

A Python Flask-based Todo application with PostgreSQL database.

## Project Structure

```
├── .env                # Database & app configuration (used by automation agent)
├── .env.example        # Template for .env
├── app.py              # Main Flask application with web + API routes
├── config.py           # Database configuration loader
├── models.py           # SQLAlchemy models
├── requirements.txt    # Python dependencies
└── templates/
    ├── index.html      # Main todo list page
    └── edit.html       # Edit todo page
```

## .env Configuration

The `.env` file contains all database and application settings. Your automation agent will use this for database setup:

| Variable       | Description                | Default                |
|---------------|----------------------------|------------------------|
| `DB_HOST`     | Database host              | `localhost`            |
| `DB_PORT`     | Database port              | `5432`                 |
| `DB_NAME`     | Database name              | `todo_app`             |
| `DB_USER`     | Database user              | `postgres`             |
| `DB_PASSWORD` | Database password          | `postgres`             |
| `DB_ENGINE`   | Database engine            | `postgresql`           |
| `DATABASE_URL`| Full connection string     | Built from above       |
| `APP_HOST`    | App host                   | `0.0.0.0`             |
| `APP_PORT`    | App port                   | `5000`                 |
| `APP_DEBUG`   | Debug mode                 | `True`                 |
| `SECRET_KEY`  | Flask secret key           | `your-secret-key-...`  |

## Setup

1. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```

2. Ensure your `.env` is configured with correct database credentials.

3. Run the app:
   ```bash
   python app.py
   ```

4. Open http://localhost:5000 in your browser.

## API Endpoints

| Method   | Endpoint               | Description        |
|----------|------------------------|--------------------|
| `GET`    | `/api/todos`           | List all todos     |
| `POST`   | `/api/todos`           | Create a todo      |
| `GET`    | `/api/todos/<id>`      | Get a single todo  |
| `PUT`    | `/api/todos/<id>`      | Update a todo      |
| `DELETE` | `/api/todos/<id>`      | Delete a todo      |
