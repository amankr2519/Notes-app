from fastapi import APIRouter, HTTPException, status, Depends, Query
from datetime import datetime
from bson import ObjectId
from typing import Optional

from app.core.database import database
from app.core.deps import get_current_user
from app.schemas.note_schema import NoteCreate, NoteResponse
from app.models.note_model import note_entity, notes_entity

router = APIRouter(
    prefix="/notes",
    tags=["Notes"]
)

# -------------------- CREATE NOTE --------------------

@router.post(
    "/",
    response_model=NoteResponse,
    status_code=status.HTTP_201_CREATED
)
async def create_note(
    note: NoteCreate,
    user=Depends(get_current_user)
):
    note_dict = note.dict()
    note_dict["created_at"] = datetime.utcnow()

    result = await database.notes.insert_one(note_dict)

    created_note = await database.notes.find_one(
        {"_id": result.inserted_id}
    )

    if not created_note:
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail="Note creation failed"
        )

    return note_entity(created_note)


# -------------------- GET ALL NOTES (Pagination + Search) --------------------

@router.get("/", response_model=list[NoteResponse])
async def get_all_notes(
    page: int = Query(1, ge=1),
    limit: int = Query(10, ge=1, le=100),
    search: Optional[str] = None
):
    skip = (page - 1) * limit

    query = {}
    if search:
        query = {
            "$or": [
                {"title": {"$regex": search, "$options": "i"}},
                {"content": {"$regex": search, "$options": "i"}},
            ]
        }

    notes_cursor = (
        database.notes
        .find(query)
        .skip(skip)
        .limit(limit)
    )

    notes = await notes_cursor.to_list(limit)
    return notes_entity(notes)


# -------------------- GET NOTE BY ID --------------------

@router.get("/{note_id}", response_model=NoteResponse)
async def get_note(note_id: str):
    if not ObjectId.is_valid(note_id):
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Invalid note id"
        )

    note = await database.notes.find_one(
        {"_id": ObjectId(note_id)}
    )

    if not note:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Note not found"
        )

    return note_entity(note)


# -------------------- UPDATE NOTE --------------------

@router.put("/{note_id}", response_model=NoteResponse)
async def update_note(
    note_id: str,
    note: NoteCreate,
    user=Depends(get_current_user)
):
    if not ObjectId.is_valid(note_id):
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Invalid note id"
        )

    updated_note = await database.notes.find_one_and_update(
        {"_id": ObjectId(note_id)},
        {"$set": note.dict()},
        return_document=True
    )

    if not updated_note:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Note not found"
        )

    return note_entity(updated_note)


# -------------------- DELETE NOTE --------------------

@router.delete(
    "/{note_id}",
    status_code=status.HTTP_204_NO_CONTENT
)
async def delete_note(
    note_id: str,
    user=Depends(get_current_user)
):
    if not ObjectId.is_valid(note_id):
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Invalid note id"
        )

    result = await database.notes.delete_one(
        {"_id": ObjectId(note_id)}
    )

    if result.deleted_count == 0:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Note not found"
        )
