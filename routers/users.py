from fastapi import APIRouter, Depends, HTTPException, status
from model.models import Task, User
from schema import schema
from database import database
from sqlalchemy.orm import Session
from hashing.hashing import Hash
from routers import dependencies

router = APIRouter(
    prefix="/users",
    tags=["users"],
)

@router.post("", response_model=schema.UserRead, status_code=status.HTTP_201_CREATED)
def create_user(request: schema.UserCreate, db: Session = Depends(database.get_db)):
    existing_user = db.query(User).filter(User.email == request.email).first()
    if existing_user:
        raise HTTPException(status_code=409, detail="Email already exists")
    hashed_password = Hash.bcrypt(request.password)
    new_user = User(
            username=request.username,
            email=request.email,
            password=hashed_password,
        )
    db.add(new_user)
    db.commit()
    db.refresh(new_user)
    return new_user

@router.get("/{id}", response_model=schema.UserRead, status_code=status.HTTP_200_OK)
def read_user_by_id(id: int, db: Session = Depends(database.get_db), current_user: schema.UserRead = Depends(dependencies.get_current_user)):
    user = db.query(User).filter(User.id == id).first()
    if not user:
        raise HTTPException(status_code=404, detail="User not found")
    return user