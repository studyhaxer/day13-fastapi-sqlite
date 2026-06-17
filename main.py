from fastapi import Depends, FastAPI, HTTPException
from sqlalchemy.orm import Session
from database import SessionLocal,engine
from models import Note
from typing import List
from schemas import NoteCreate, NoteUpdate, NoteOut
import models
models.Base.metadata.create_all(bind=engine)
def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()
        
app = FastAPI()

@app.get("/notes", response_model=List[NoteOut])
def get_all_notes(keyword: str = None, db: Session = Depends(get_db)):
    if keyword is not None:
        req_notes = db.query(Note).filter(Note.title.contains(keyword)).all()
        if req_notes:
            return req_notes
        raise HTTPException(status_code=404, detail="No Note Exist. ")
    notes = db.query(Note).all()
    if not notes:
        raise HTTPException(status_code=404, detail="No Note Exist. ")
    return notes

@app.get("/notes/important", response_model=List[NoteOut])
def get_note_by_imp(db: Session = Depends(get_db)):
    notes = db.query(Note).filter(Note.is_important == True).all()
    if notes:
        return notes
    else:   
        raise HTTPException(status_code=404, detail="Note not found")

@app.get("/notes/{note_id}", response_model=NoteOut)
def get_note_by_id(note_id: int, db: Session = Depends(get_db)):
    note = db.query(Note).filter(Note.id == note_id).first()
    if note:
        return note
    raise HTTPException(status_code=404, detail="Note not found")

@app.post("/notes", response_model=NoteOut)
def create_notes(note:NoteCreate, db: Session = Depends(get_db)):
    title = note.title.strip()
    content = note.content.strip()
    if not title or not content:
        raise HTTPException(status_code=422, detail="Title and content cannot be empty")
    new_note = Note(title=title, content=content, is_important=note.is_important)
    db.add(new_note)
    db.commit()
    db.refresh(new_note)
    return new_note

@app.delete("/notes/{note_id}")
def del_note_by_id(note_id: int, db: Session = Depends(get_db)):
    note = db.query(Note).filter(Note.id == note_id).first()
    if not note:
        raise HTTPException(status_code=404, detail="Note not found")
    db.delete(note)
    db.commit()
    return{"msg": "Note is Deleted Successfully. "}

@app.put("/notes/{note_id}", response_model=NoteOut)
def update_note(note_id: int, note: NoteUpdate, db: Session = Depends(get_db)):
        fetchednote = db.query(Note).filter(Note.id == note_id).first()
        if not fetchednote:
            raise HTTPException(status_code=404, detail="Note not found. ")
        if note.title is not None:
            fetchednote.title = note.title
        if note.content is not None:
            fetchednote.content = note.content
        if note.is_important is not None:
            fetchednote.is_important = note.is_important
        db.commit()
        db.refresh(fetchednote)
        return fetchednote