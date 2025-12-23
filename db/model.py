from datetime import datetime
from sqlalchemy import Column, Integer, String, Text, DateTime
from sqlalchemy.sql import func
from db.db import Base

# SQLAlchemy model
class Book(Base):
    """Book model representing a book in the bookstore.
    
    Attributes:
        id: Primary key
        title: Title of the book
        description: Detailed description of the book
        author: Name of the author
        year: Publication year
        created_at: Timestamp when the record was created
        updated_at: Timestamp when the record was last updated
    """
    __tablename__ = "books"  # Using lowercase for table name as per PostgreSQL conventions

    id = Column(Integer, primary_key=True, index=True, autoincrement=True)
    title = Column(String(255), nullable=False, index=True)
    description = Column(Text, nullable=True)
    author = Column(String(100), nullable=False, index=True)
    year = Column(Integer, nullable=False)
    created_at = Column(DateTime(timezone=True), server_default=func.now())
    updated_at = Column(DateTime(timezone=True), onupdate=func.now())

#"dunder" (double-underscore) or magic method that provides the official string representation of an object
    def __repr__(self) -> str:
        return f"<Book(id={self.id}, title='{self.title}', author='{self.author}')>"