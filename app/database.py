import sqlite3
import os

DATABASE_NAME = 'intern.db'

def create_tables():
    conn = None
    try:
        conn = sqlite3.connect(DATABASE_NAME)
        cursor = conn.cursor()

        print(f"데이터베이스 '{DATABASE_NAME}'에 연결되었습니다.")

        # users 테이블 생성
        cursor.execute("""
            CREATE TABLE IF NOT EXISTS users (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                name TEXT NOT NULL,
                email TEXT UNIQUE NOT NULL, -- 이메일 UNIQUE 제약 조건 추가 (과제 1)
                age INTEGER,
                created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
            );
        """)
        print("테이블 'users' 생성 완료.")

        # posts 테이블 생성
        cursor.execute("""
            CREATE TABLE IF NOT EXISTS posts (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                user_id INTEGER NOT NULL,
                title TEXT NOT NULL,
                content TEXT,
                created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                FOREIGN KEY (user_id) REFERENCES users(id) ON DELETE CASCADE
            );
        """)
        print("테이블 'posts' 생성 완료.")

        # comments 테이블 생성
        cursor.execute("""
            CREATE TABLE IF NOT EXISTS comments (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                post_id INTEGER NOT NULL,
                user_id INTEGER NOT NULL,
                comment TEXT NOT NULL,
                created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                FOREIGN KEY (post_id) REFERENCES posts(id) ON DELETE CASCADE,
                FOREIGN KEY (user_id) REFERENCES users(id) ON DELETE CASCADE
            );
        """)
        print("테이블 'comments' 생성 완료.")

        conn.commit()
    except sqlite3.Error as e:
        print(f"데이터베이스 오류: {e}")
        if conn:
            conn.rollback()
    finally:
        if conn:
            conn.close()
            print("데이터베이스 연결 해제.")

if __name__ == "__main__":
    create_tables()