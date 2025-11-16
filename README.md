# Simple Text File Viewer (FastAPI)

A minimal FastAPI application that accepts a plain-text file upload and returns its contents as plain text. It now includes a very simple browser UI (single static HTML page) served directly by the FastAPI app.

- Single-file backend core: `main.py`
- Minimal frontend: `frontend/index.html` (served from `GET /`)
- No database, no build step, no frameworks for the UI

## Features
- `GET /` serves a minimal HTML page with a file picker and an Upload button.
- `POST /upload` accepts a `.txt` file and returns its contents as plain text.
- `GET /health` returns `ok` for a simple health check.
- Basic validation prefers `.txt` and `text/plain` uploads.
- UTF-8 decoding with graceful fallback (`errors="replace"`).

## Requirements
- Python 3.8+
- pip (or another Python package manager)

## Installation
1. (Recommended) Create and activate a virtual environment:
   ```bash
   python -m venv .venv
   # Windows
   .venv\Scripts\activate
   # macOS/Linux
   source .venv/bin/activate
   ```
2. Install dependencies:
   ```bash
   pip install fastapi uvicorn
   ```

## Run the server
```bash
uvicorn main:app --reload
```
- App URL: http://localhost:8000
- Interactive docs (optional): http://localhost:8000/docs

## Using the Browser UI
1. Start the server as shown above.
2. Open http://localhost:8000 in your browser.
3. Choose a `.txt` file using the file input, then click "Upload".
4. The file contents will be displayed below the form.

Notes:
- The UI sends a `multipart/form-data` POST request to `/upload` with form field `file`.
- Errors (like invalid file types) are shown inline in the page.

## API Endpoints

### GET /
- Serves the simple frontend HTML page (`frontend/index.html`).

### POST /upload
- Upload a text file using form field name `file`.
- Response: The file contents as `text/plain`.
- Content-Type handling:
  - Accepts `text/plain` and `application/octet-stream`.
  - If the content type is different, the app falls back to a `.txt` filename check.
  - Otherwise, responds with `400`.

Example responses:
- 200 OK: The text content of the uploaded file.
- 400 Bad Request: If the file is not a `.txt` or not plain text.

Curl example:
```bash
curl -s -X POST -F "file=@path/to/file.txt" http://localhost:8000/upload
```

HTTPie example:
```bash
http -f POST :8000/upload file@path/to/file.txt
```

Python (requests) example:
```python
import requests

with open("path/to/file.txt", "rb") as f:
    files = {"file": ("file.txt", f, "text/plain")}
    r = requests.post("http://localhost:8000/upload", files=files)
    r.raise_for_status()
    print(r.text)
```

### GET /health
- Returns `ok` as `text/plain`.

## Behavior and Notes
- Decoding: The server attempts to decode as UTF-8. If a `UnicodeDecodeError` occurs, it retries with `errors="replace"` to avoid failure.
- Validation: Prefers `text/plain` uploads. If a client sets a different `Content-Type`, the app will accept it if the filename ends with `.txt`. Otherwise, it returns `400`.
- No storage: Files are not saved on disk; they are read from memory and immediately returned.
- Simple UI: The static HTML/JS is served directly from the root endpoint without any build tooling.

## Common Issues
- 400 Bad Request: Ensure you are uploading a `.txt` file or using `Content-Type: text/plain`.
- Character encoding: If your file is not UTF-8 encoded, some characters may appear as replacement symbols due to the `errors="replace"` fallback.

## Optional Enhancements
- Enforce strict `text/plain` and `.txt` checks.
- Add a maximum file size limit and reject large files.
- Return JSON with metadata (e.g., filename, size) in addition to content.
- Add CORS if hosting the UI separately.
- Add tests using `pytest` and `httpx`.
- Create a Dockerfile for containerized runs.

## Project Files
- `main.py`: The FastAPI application (serves the UI and the upload API).
- `frontend/index.html`: Minimal UI for uploading and viewing text files.
- `README.md`: This document.

## License
This project is provided as-is, with no specific license declared. Add a license if needed.
