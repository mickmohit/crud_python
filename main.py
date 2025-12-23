# main.py
from fastapi import FastAPI, Depends, HTTPException, status, Query
from fastapi.middleware.cors import CORSMiddleware
from typing import List, Optional
import uvicorn
from sqlalchemy.orm import Session

from db.db import get_db, create_tables
from schemas.schemas import BookCreate, BookUpdate, Book as BookSchema
from services import services  # Import the services module

# Rest of your code remains the same, just update the response_model to use BookSchema

# Create database tables
create_tables()

app = FastAPI(
    title="Bookstore API",
    description="A simple CRUD API for managing books",
    version="1.0.0"
)

# CORS middleware configuration
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # In production, replace with specific origins
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Health check endpoint
@app.get("/health", status_code=status.HTTP_200_OK)
async def health_check():
    """Health check endpoint."""
    return {"status": "healthy"}

# Book endpoints
@app.post("/books/", response_model=BookSchema, status_code=status.HTTP_201_CREATED)
def create_book(book: BookCreate, db: Session = Depends(get_db)):
    """Create a new book."""
    return services.create_book(db=db, data=book)

@app.get("/books/", response_model=List[BookSchema])
def read_books(
    skip: int = 0,
    limit: int = Query(100, le=1000),
    title: Optional[str] = None,
    author: Optional[str] = None,
    year: Optional[int] = None,
    db: Session = Depends(get_db)
):
    """Get a list of books with optional filtering."""
    return services.get_books(
        db=db, 
        skip=skip, 
        limit=limit, 
        title=title, 
        author=author, 
        year=year
    )

@app.get("/books/{book_id}", response_model=BookSchema)
def read_book(book_id: int, db: Session = Depends(get_db)):
    """Get a specific book by ID."""
    return services.get_book(db=db, book_id=book_id)

@app.put("/books/{book_id}", response_model=BookSchema)
def update_book(
    book_id: int, 
    book_update: BookUpdate, 
    db: Session = Depends(get_db)
):
    """Update a book."""
    return services.update_book(db=db, book_id=book_id, book_update=book_update)

@app.delete("/books/{book_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_book(book_id: int, db: Session = Depends(get_db)):
    """Delete a book."""
    services.delete_book(db=db, book_id=book_id)
    return None

if __name__ == "__main__":
    import uvicorn
    uvicorn.run("main:app", host="0.0.0.0", port=8000, reload=True)
