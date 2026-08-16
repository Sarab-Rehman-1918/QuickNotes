import models
from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel

from database import get_db, init_db

app = FastAPI()

# Allow the frontend (served from a different origin, e.g. a local file
# or a dev server on a different port) to call this API.
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)


@app.on_event("startup")
def on_startup():
    # Make sure the notes table exists before any request hits the DB.
    init_db()


class NoteIn(BaseModel):
    title: str
    content: str = ""


@app.get("/notes")
def read_notes():
    conn = get_db()
    notes = models.get_all_notes(conn)
    conn.close()
    return notes


@app.post("/notes")
def create_note(note: NoteIn):
    conn = get_db()
    note_id = models.insert_note(conn, note.title, note.content)
    conn.close()
    return {"message": "Note created successfully", "id": note_id}


@app.delete("/notes/{note_id}")
def delete_note(note_id: int):
    conn = get_db()
    deleted = models.delete_note(conn, note_id)
    conn.close()

    if not deleted:
        raise HTTPException(status_code=404, detail="Note not found")

    return {"message": "Note deleted successfully"}
