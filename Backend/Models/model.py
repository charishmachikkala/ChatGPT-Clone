from sqlalchemy import Column, String, ForeignKey
from sqlalchemy.orm import relationship
from Databases.database import Base
from utils.uuid_generator import generate_uuid

class Users(Base):
    __tablename__ = "users"
    user_id = Column(String(36), primary_key=True, default=generate_uuid)
    name = Column(String(50), unique=True)
    password = Column(String(128))

    sessions = relationship("Sessions", back_populates="user")

class Sessions(Base):
    __tablename__ = "sessions"
    session_id = Column(String(36), primary_key=True, default=generate_uuid)
    user_id = Column(String(36), ForeignKey("users.user_id"))

    user = relationship("Users", back_populates="sessions")
    conversations = relationship("Conversations", back_populates="session")

class Conversations(Base):
    __tablename__ = "conversations"
    conv_id = Column(String(36), primary_key=True, default=generate_uuid)
    session_id = Column(String(36), ForeignKey("sessions.session_id"))
    user_prompt = Column(String(500))
    bot_prompt = Column(String(500))

    session = relationship("Sessions", back_populates="conversations")