from db.model import Book
from sqlalchemy.orm import Session
from schemas.schemas import BookCreate, BookUpdate
from typing import Optional, List


def create_book(db: Session, data: BookCreate)-> Book:
    #book_instance = Book(**data.model_dump()) #passing data dump and ** means address of data
    book_instance = Book(**data.dict())  # Unpack the dictionary
    db.add(book_instance)
    db.commit()
    db.refresh(book_instance)
    return book_instance

def get_books(
    db: Session,
    skip: int = 0,
    limit: int = 100,
    title: Optional[str] = None,
    author: Optional[str] = None,
    year: Optional[int] = None
) -> List[Book]:
    """Get a list of books with optional filtering."""
    query = db.query(Book)
    
    # Apply filters if provided
    if title:
        query = query.filter(Book.title.ilike(f"%{title}%"))
    if author:
        query = query.filter(Book.author.ilike(f"%{author}%"))
    if year:
        query = query.filter(Book.year == year)
    
    return query.offset(skip).limit(limit).all()

def get_book(db: Session, book_id: int) -> Optional[Book]:
    """Get a single book by ID."""
    return db.query(Book).filter(Book.id == book_id).first()

def update_book(
    db: Session,
    book_id: int,
    book_update: BookUpdate
) -> Optional[Book]:
    """Update an existing book."""
    db_book = get_book(db, book_id)
    if not db_book:
        return None
    
    update_data = book_update.dict(exclude_unset=True)
    for field, value in update_data.items():
        setattr(db_book, field, value)
    
    db.commit()
    db.refresh(db_book)
    return db_book

def delete_book(db: Session, book_id: int) -> bool:
    """Delete a book by ID."""
    db_book = get_book(db, book_id)
    if not db_book:
        return False
    
    db.delete(db_book)
    db.commit()
    return True