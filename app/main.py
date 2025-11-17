from fastapi import FastAPI, HTTPException, status, Depends
from pydantic import BaseModel, EmailStr, Field
from typing import List, Optional, Generator
import sqlite3
from datetime import datetime


DATABASE_NAME = 'intern.db'


def get_db() -> Generator[sqlite3.Connection, None, None]:
    """데이터베이스 연결 및 해제 관리 함수"""
    conn = sqlite3.connect(DATABASE_NAME)
    conn.row_factory = sqlite3.Row  
    conn.execute("PRAGMA foreign_keys = ON;") 
    try:

        yield conn
    finally:

        conn.close()


class UserCreate(BaseModel):
    name: str = Field(..., min_length=2, description="사용자 이름(최소 2자 이상)")
    email: EmailStr = Field(..., description="이메일 주소")
    age: Optional[int] = Field(None, gt=0, lt=150, description="사용자 나이 (0 < 나이 < 150)")


class User(UserCreate):
    id: int
    created_at: datetime 

class Comment(BaseModel):
    id: int
    post_id: int
    user_id: int
    comment: str
    created_at: datetime
    user_name: Optional[str] = None 


class PostWithUserInfo(BaseModel):
    post_id: int
    title: str
    content: Optional[str]
    post_created_at: datetime
    user_id: int
    user_name: str
    user_email: EmailStr


app = FastAPI(
    title="SQLite 및 FastAPI 통합 API (과제 5)",
    description="FastAPI 애플리케이션에 SQLite 데이터베이스 연결 및 필수 CRUD 구현",
    version="1.0.0"
)


def parse_sqlite_datetime(dt_str):
    if isinstance(dt_str, str):
        try:
            return datetime.strptime(dt_str.split('.')[0], '%Y-%m-%d %H:%M:%S')
        except ValueError:
            return datetime.now()
    return dt_str


@app.get("/users", response_model=List[User], summary="모든 사용자 조회 (DB)", description="SQLite에서 모든 사용자 목록을 조회합니다.")
def get_all_users_api(conn: sqlite3.Connection = Depends(get_db)):
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM users ORDER BY id ASC")
    
    users = []
    for row in cursor.fetchall():
        user_dict = dict(row)
        user_dict['created_at'] = parse_sqlite_datetime(user_dict['created_at'])
        users.append(user_dict)

    return users

@app.post("/users", response_model=User, status_code=status.HTTP_201_CREATED, summary="새 사용자 생성 (DB)", description="새 사용자를 DB에 추가합니다. 이메일 중복 시 400 에러 발생.")
def create_user_api(user_data: UserCreate, conn: sqlite3.Connection = Depends(get_db)):
    cursor = conn.cursor()
    try:
        cursor.execute(
            "INSERT INTO users (name, email, age) VALUES (?, ?, ?)",
            (user_data.name, user_data.email, user_data.age)
        )
        conn.commit()
        
        user_id = cursor.lastrowid
        cursor.execute("SELECT * FROM users WHERE id = ?", (user_id,))
        new_user = cursor.fetchone()
        
        if not new_user:
             raise HTTPException(status_code=500, detail="사용자 생성 후 조회 실패")
        
        user_dict = dict(new_user)
        user_dict['created_at'] = parse_sqlite_datetime(user_dict['created_at'])
             
        return user_dict
        
    except sqlite3.IntegrityError:
        raise HTTPException(status_code=400, detail="이메일이 이미 사용 중입니다.")
    except sqlite3.Error as e:
        raise HTTPException(status_code=500, detail=f"데이터베이스 오류: {e}")


@app.get("/posts", response_model=List[PostWithUserInfo], summary="게시글 목록 및 작성자 정보 조회 (JOIN)", description="게시글과 작성자의 이름/이메일을 JOIN하여 함께 조회합니다.")
def get_posts_with_users_api(conn: sqlite3.Connection = Depends(get_db)):
    cursor = conn.cursor()
    cursor.execute("""
        SELECT 
            p.id AS post_id, p.title, p.content, p.created_at AS post_created_at, p.user_id,
            u.name AS user_name, u.email AS user_email
        FROM posts p
        JOIN users u ON p.user_id = u.id
        ORDER BY p.id DESC
    """)
    posts = [dict(row) for row in cursor.fetchall()]
    return posts



@app.get("/posts/{post_id}/comments", response_model=List[Comment], summary="특정 게시글의 모든 댓글 조회", description="특정 게시글 ID에 달린 모든 댓글과 작성자 이름을 조회합니다.")
def get_post_comments_api(post_id: int, conn: sqlite3.Connection = Depends(get_db)):
    cursor = conn.cursor()
    
    cursor.execute("SELECT id FROM posts WHERE id = ?", (post_id,))
    if cursor.fetchone() is None:
        raise HTTPException(status_code=404, detail=f"게시글 ID {post_id}를 찾을 수 없습니다.")
        
    cursor.execute("""
        SELECT 
            c.id, c.post_id, c.user_id, c.comment, c.created_at, 
            u.name AS user_name 
        FROM comments c
        JOIN users u ON c.user_id = u.id
        WHERE c.post_id = ?
        ORDER BY c.created_at ASC
    """, (post_id,))
    
    comments = [dict(row) for row in cursor.fetchall()]
    return comments