# Report Web Application

A Flask-based web application that allows users to query an employee database using natural language. The application uses OpenAI to convert natural language questions into SQL queries.

## Features

- Natural language to SQL query conversion using OpenAI
- Query employee database (SQLite)
- Display results in HTML format
- RESTful API design

## Project Structure

```
demo-report-app-20251113/
├── controller/          # Route handlers
├── service/            # Business logic
├── repository/         # Database operations
├── model/             # Data models
├── templates/         # HTML templates
├── static/            # CSS, JS files
├── config.py          # Configuration settings
├── app.py             # Application entry point
├── init_db.py         # Database initialization
└── requirements.txt   # Python dependencies
```

## Setup Instructions

1. **Clone the repository**
   ```bash
   git clone <repository-url>
   cd demo-report-app-20251113
   ```

2. **Create a virtual environment**
   ```bash
   python3 -m venv venv
   source venv/bin/activate  # On Windows: venv\Scripts\activate
   ```

3. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

4. **Set up environment variables**
   ```bash
   cp .env.example .env
   # Edit .env and add your OPENAI_API_KEY
   ```

5. **Initialize the database**
   ```bash
   python init_db.py
   ```

6. **Run the application**
   ```bash
   python app.py
   ```

7. **Access the application**
   Open your browser and navigate to `http://localhost:5000`

## Usage

1. Enter a natural language question in the textarea (e.g., "Show me all employees in the IT department")
2. Click "Generate Report"
3. View the SQL query and results

## Example Questions

- "Show me all employees"
- "What is the average salary by department?"
- "List employees older than 30"
- "Find employees in the IT department with salary greater than 60000"

## Environment Variables

- `SECRET_KEY`: Flask secret key for session management
- `DATABASE_PATH`: Path to SQLite database file (default: test_db.db)
- `OPENAI_API_KEY`: Your OpenAI API key (required)
- `OPENAI_MODEL`: OpenAI model to use (default: gpt-3.5-turbo)

## Testing

Run tests using pytest:
```bash
pytest
```

## License

MIT
