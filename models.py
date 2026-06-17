'''
HINTS BY @STUDYHAXER(HAFIZ ATTA UR RAHMAN)
YOU HAVE TO CREATE CLASS WITH ATTRIBUTES, SQLALCHEMY ITSELF CREATES TABLE FOR YOU
'''
from sqlalchemy import Column, Integer, String, Boolean
from database import Base
class Note(Base):
    __tablename__ = "notes"
    id           = Column(Integer, primary_key=True, index=True)
    title        = Column(String, nullable=False)
    content      = Column(String, nullable=False)
    is_important = Column(Boolean, default=False)