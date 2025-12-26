from datetime import datetime


def note_entity(note: dict) -> dict:
    return {
        "id": str(note["_id"]),
        "title": note["title"],
        "content": note["content"],
        "created_at": note["created_at"],
    }


def notes_entity(notes) -> list:
    return [note_entity(note) for note in notes]
