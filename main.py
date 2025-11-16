from fastapi import FastAPI, UploadFile, File, HTTPException
from fastapi.responses import PlainTextResponse, FileResponse

app = FastAPI(title="Simple Text File Viewer")


@app.get("/")
async def root():
    # Serve the simple frontend
    return FileResponse("frontend/index.html")


@app.post("/upload", response_class=PlainTextResponse)
async def upload_text_file(file: UploadFile = File(...)) -> str:
    # Basic validation: allow text/plain; some clients might send application/octet-stream.
    allowed_content_types = {"text/plain", "application/octet-stream"}
    if file.content_type not in allowed_content_types:
        # If content type isn't recognized, fall back to filename check.
        if not (file.filename and file.filename.lower().endswith(".txt")):
            raise HTTPException(status_code=400, detail="Only plain text files (.txt) are supported")

    # Read file content (kept simple as requested)
    data = await file.read()

    # Decode as UTF-8; replace errors to avoid failures on odd encodings
    try:
        text = data.decode("utf-8")
    except UnicodeDecodeError:
        text = data.decode("utf-8", errors="replace")

    return text


# Optional: simple health check
@app.get("/health", response_class=PlainTextResponse)
async def health() -> str:
    return "ok"

# To run:
#   uvicorn main:app --reload
