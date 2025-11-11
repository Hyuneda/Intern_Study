from fastapi import (
    FastAPI, HTTPException, status, Query,
) 
from pydantic import BaseModel, EmailStr, Field
from typing import Dict, List, Optional


# CRUP API (Create, Read, Update, Delete)

class UserCreate(BaseModel):
    name: str = Field(..., min_length=2, description="사용자 이름(최소 2자 이상)")
    email: EmailStr = Field(..., description="이메일 주소")
    age: int = Field(..., gt=0, lt=150, description="사용자 나이 (0 < 나이 < 150)")

class User(UserCreate):
    id: int = Field(..., description="사용자 ID")

class HealthStatus(BaseModel):
    status: str

fake_db: Dict[int, User] = {}
next_id: int = 1

app = FastAPI(
    title="User API",
    description="과제 4가지 구현한 FastAPI app",
    version="1.0.0"
)

# Hello World API
@app.get("/", summary="루트 경로", description="환영 메세지 반환")
async def read_root():
    return {"message": "Hello World"}

@app.get("/health", response_model=HealthStatus, summary="Health Check", description="app 상태 확인")
async def health_check():
    return {"status": "ok"}

# Create


@app.post("/users", response_model=User, status_code=status.HTTP_201_CREATED, summary="사용자 생성", description="사용자 생성 시 문제 있으면 유효성 검사 자동 적용")
async def create_user(user_data: UserCreate):
    global next_id
    new_user = User(
        id = next_id,
        name = user_data.name,
        email = user_data.email,
        age = user_data.age
    )

    fake_db[next_id] = new_user
    next_id += 1

    return new_user
# Read

@app.get(
    "/users", 
    response_model=List[User], 
    summary="모든 사용자 조회", 
    description="저장된 모든 사용자 정보 목록을 반환합니다."
)
async def read_users():
    # 쿼리 파라미터 없이 모든 데이터를 반환합니다.
    return list(fake_db.values())

@app.get("/users/{user_id}", response_model=User, summary="특정 사용자 조회", description="user_id에 해당하는 사용자 정보 반환")
async def read_user(user_id: int):
    
    if user_id not in fake_db:
        raise HTTPException(status_code=404, detail="User not found")
    return fake_db[user_id]


# Update
@app.put("/users/{user_id}", response_model=User, summary="사용자 정보 수정", description="user_id에 해당하는 사용자 정보 수정")
async def update_user(user_id: int, user_data: UserCreate):
    if user_id not in fake_db:
        raise HTTPException(status_code=404, detail="User not found")
    
    updated_user = User(
        id=user_id,
        name=user_data.name,
        email=user_data.email,
        age=user_data.age
    )
    fake_db[user_id] = updated_user
    return updated_user


@app.delete("/users/{user_id}", status_code=status.HTTP_200_OK, summary="사용자 삭제", description="삭제 성공 메세지 반환")
async def delete_user(user_id: int):
    if user_id not in fake_db:
        raise HTTPException(status_code=404, detail="User not found")
    del fake_db[user_id]
    return {"message": "User deleted"}

