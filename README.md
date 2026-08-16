# Notely

A simple full-stack notes app built with **FastAPI** (backend) and **vanilla HTML/JS** (frontend). Create, view, and delete notes stored in a local SQLite database.

## Features

- Add notes with a title and content
- View all saved notes
- Delete notes
- No frontend framework or build step — just open an HTML file
- SQLite database, auto-created on first run

## Tech Stack

- **Backend:** Python, FastAPI, SQLite
- **Frontend:** HTML, CSS, JavaScript (no dependencies)

## Project Structure

```
.
├── main.py            # FastAPI app and API routes
├── database.py         # SQLite connection and schema setup
├── models.py           # Database queries (insert, fetch, delete)
├── index.html           # Frontend UI
├── requirements.txt    # Python dependencies
└── README.md
```

## Getting Started

### Prerequisites

- Python 3.9+
- pip

### Installation

1. Clone the repository
   ```bash
   git clone https://github.com/<your-username>/notely.git
   cd notely
   ```

2. Create and activate a virtual environment
   ```bash
   python3 -m venv venv
   source venv/bin/activate   # On Windows: venv\Scripts\activate
   ```

3. Install dependencies
   ```bash
   pip install -r requirements.txt
   ```

### Running the App

1. Start the backend server
   ```bash
   uvicorn main:app --reload
   ```
   The API will be running at `http://127.0.0.1:8000`. The SQLite database (`notes.db`) is created automatically on first run.

2. Open the frontend
   Simply open `index.html` in your browser (double-click it, or right-click → Open With → your browser).

3. Start adding notes! They'll appear on the page and persist in `notes.db`.

## API Reference

| Method | Endpoint       | Description        |
|--------|----------------|---------------------|
| GET    | `/notes`       | Get all notes       |
| POST   | `/notes`       | Create a new note   |
| DELETE | `/notes/{id}`  | Delete a note by ID |

**POST `/notes` request body:**
```json
{
  "title": "My Note",
  "content": "Note content here"
}
```

## License

This project is open source and available under the [MIT License](LICENSE).
