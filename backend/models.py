from sqlalchemy import Column, Integer, String, ForeignKey
from database import Base
from pydantic import BaseModel, field_validator
import re

EMAIL_REGEX = re.compile(r'^[^@\s]+@[^@\s]+\.[^@\s]+$')


def _clean_email(v: str) -> str:
    v = v.strip().lower()
    if not EMAIL_REGEX.match(v):
        raise ValueError('Adresse email invalide')
    return v

class Person(Base):
    __tablename__ = "persons"
    
    id = Column(Integer, primary_key=True, index=True)
    nom = Column(String, index=True)
    prenom = Column(String, index=True)
    telephone = Column(String, index=True)
    user_id = Column(Integer, ForeignKey('users.id'), nullable=False)


class PersonCreate(BaseModel):
    nom: str
    prenom: str
    telephone: str
    user_id: int


class PersonResponse(BaseModel):
    id: int
    nom: str
    prenom: str
    telephone: str
    user_id: int
    
    class Config:
        from_attributes = True


class User(Base):
    __tablename__ = "users"
    
    id = Column(Integer, primary_key=True, index=True)
    nom = Column(String, index=True)
    prenom = Column(String, index=True)
    email = Column(String, unique=True, index=True, nullable=False)
    mot_de_passe = Column(String, nullable=False)


class UserCreate(BaseModel):
    nom: str
    prenom: str
    email: str
    mot_de_passe: str

    @field_validator('email')
    @classmethod
    def validate_email(cls, v):
        return _clean_email(v)

    @field_validator('mot_de_passe')
    @classmethod
    def validate_password(cls, v):
        if len(v) < 6:
            raise ValueError('Le mot de passe doit contenir au moins 6 caractères')
        return v


class UserLogin(BaseModel):
    email: str
    mot_de_passe: str

    @field_validator('email')
    @classmethod
    def validate_email(cls, v):
        return v.strip().lower()
    

class UserResponse(BaseModel):
    id: int
    nom: str
    prenom: str
    email: str
    
    class Config:
        from_attributes = True

