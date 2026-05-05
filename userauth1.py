# pip install fastapi uvicorn sqlalchemy psycopg2 pydantic

from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from sqlalchemy import create_engine, Column, Integer, String
from sqlalchemy.orm import sessionmaker, declarative_base

# ================= DATABASE =================
DATABASE_URL = "postgresql://postgres:admin123@localhost:5432/TaskHub2"

engine = create_engine(DATABASE_URL)
SessionLocal = sessionmaker(bind=engine)
Base = declarative_base()

# ================= MODEL =================
class UserAuth(Base):   # 👈 class name

    __tablename__ = "userauth"   # 👈 table name SAME style (not 'users')

    id = Column(Integer, primary_key=True, index=True)
    name = Column(String)
    mobile = Column(String)
    email = Column(String, unique=True)
    password = Column(String)

# Create table automatically
Base.metadata.create_all(bind=engine)

# ================= FASTAPI =================
app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# ================= REQUEST MODELS =================
class RegisterRequest(BaseModel):
    name: str
    mobile: str
    email: str
    password: str

class LoginRequest(BaseModel):
    email: str
    password: str

# ================= REGISTER =================
@app.post("/register")
def register(user: RegisterRequest):
    db = SessionLocal()

    existing_user = db.query(UserAuth).filter(UserAuth.email == user.email).first()
    if existing_user:
        db.close()
        raise HTTPException(status_code=400, detail="User already exists")

    new_user = UserAuth(
        name=user.name,
        mobile=user.mobile,
        email=user.email,
        password=user.password
    )

    db.add(new_user)
    db.commit()
    db.refresh(new_user)
    db.close()

    return {
        "message": "User registered successfully",
        "user_id": new_user.id
    }

# ================= LOGIN =================
@app.post("/login")
def login(data: LoginRequest):
    db = SessionLocal()

    user = db.query(UserAuth).filter(
        UserAuth.email == data.email,
        UserAuth.password == data.password
    ).first()

    db.close()

    if user:
        return {
            "status": 1,
            "message": "Login successful",
            "name": user.name
        }
    else:
        return {
            "status": 0,
            "message": "Invalid credentials"
        }