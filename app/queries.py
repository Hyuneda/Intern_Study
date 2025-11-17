import sqlite3
from contextlib import contextmanager

@contextmanager
def get_db(db_name='intern.db'):
    conn = sqlite3.connect(db_name)
    conn.row_factory = sqlite3.Row
    conn.execute("PRAGMA foreign_keys = ON;")
    try:
        yield conn
    finally:
        conn.close()


# 기본 조회
def get_all_users():
    """모든 사용자 조회"""
    with get_db() as conn:
        cursor = conn.cursor()
        cursor.execute("SELECT * FROM users;")
        return [dict(row) for row in cursor.fetchall()]
    
# 특정 사용자 조회
def get_user_by_id(user_id: int):
    """ID로 사용자 조회"""
    with get_db() as conn:
        cursor = conn.cursor()
        cursor.execute("SELECT * FROM users WHERE id = ?;", (user_id,))
        row = cursor.fetchone()
        return dict(row) if row else None
    
# 조건부 조회
def get_users_by_age_range(min_age: int, max_age: int):
    """나이 범위로 사용자 검색"""
    with get_db() as conn:
        cursor = conn.cursor()
        cursor.execute("SELECT * FROM users WHERE age BETWEEN ? AND ?;", (min_age, max_age))
        return [dict(row) for row in cursor.fetchall()]
    
def search_posts_by_title(keyword: str):
    """제목에 키워드가 포함된 게시글 검색 (누락된 기능 추가)"""
    with get_db() as conn:
        cursor = conn.cursor()
        search_term = f'%{keyword}%'
        cursor.execute("""
            SELECT * FROM posts WHERE title LIKE ? ORDER BY created_at DESC
        """, (search_term,))
        return [dict(row) for row in cursor.fetchall()]

    
# JOIN 쿼리
def get_posts_with_user_info():
    """게시물과 작성자 정보 함께 조회"""
    with get_db() as conn:
        cursor = conn.cursor()
        cursor.execute("""
            SELECT 
                p.id AS post_id, p.title, p.content, p.created_at AS post_created_at,
                u.id AS user_id, u.name AS user_name, u.email AS user_email
            FROM posts p
            JOIN users u ON p.user_id = u.id
            ORDER BY p.id DESC
        """)
        return [dict(row) for row in cursor.fetchall()]
    
def get_post_with_comments(post_id: int):
    """특정 게시글과 모든 댓글 조회"""
    with get_db() as conn:
        cursor = conn.cursor()
        
        # 게시글 정보 조회
        cursor.execute("""
            SELECT p.*, u.name AS user_name
            FROM posts p
            JOIN users u ON p.user_id = u.id
            WHERE p.id = ?
        """, (post_id,))
        post_row = cursor.fetchone()
        post = dict(post_row) if post_row else None
        
        if not post:
            return None

        # 댓글 정보 조회
        cursor.execute("""
            SELECT c.*, u.name AS user_name
            FROM comments c
            JOIN users u ON c.user_id = u.id
            WHERE c.post_id = ?
            ORDER BY c.created_at ASC
        """, (post_id,))
        comments = [dict(row) for row in cursor.fetchall()]

        post['comments'] = comments
        return post


# 집계 함수
def get_user_post_count():
    """각 사용자별 게시글 수"""
    with get_db() as conn:
        cursor = conn.cursor()
        cursor.execute("""
            SELECT 
                u.name, 
                COUNT(p.id) AS post_count
            FROM users u
            LEFT JOIN posts p ON u.id = p.user_id
            GROUP BY u.id, u.name
            ORDER BY post_count DESC, u.name ASC
        """)
        return [dict(row) for row in cursor.fetchall()]

def get_popular_posts():
    """댓글이 가장 많은 게시글 TOP 5"""
    with get_db() as conn:
        cursor = conn.cursor()
        cursor.execute("""
            SELECT 
                p.id AS post_id, 
                p.title, 
                COUNT(c.id) AS comment_count
            FROM posts p
            LEFT JOIN comments c ON p.id = c.post_id
            GROUP BY p.id, p.title
            ORDER BY comment_count DESC, p.id DESC
            LIMIT 5
        """)
        return [dict(row) for row in cursor.fetchall()]
    
# 과제 4: 데이터 수정 및 삭제

# UPDATE
def update_user_email(user_id: int, new_email: str):
    """사용자 이메일 업데이트"""
    with get_db() as conn:
        try:
            cursor = conn.cursor()
            cursor.execute(
                "UPDATE users SET email = ? WHERE id = ?", 
                (new_email, user_id)
            )
            conn.commit()
            return cursor.rowcount 
        except sqlite3.IntegrityError:
            print(f"오류: 이메일 '{new_email}'은 이미 사용 중입니다.")
            return 0
        except sqlite3.Error as e:
            print(f"이메일 업데이트 오류: {e}")
            return 0


def update_post_content(post_id: int, new_title: str, new_content: str):
    """게시글 수정 (제목, 내용)"""
    with get_db() as conn:
        try:
            cursor = conn.cursor()
            cursor.execute(
                "UPDATE posts SET title = ?, content = ? WHERE id = ?",
                (new_title, new_content, post_id)
            )
            conn.commit()
            return cursor.rowcount
        except sqlite3.Error as e:
            print(f"게시글 수정 오류: {e}")
            return 0

# DELETE
def delete_comment(comment_id: int):
    """댓글 삭제"""
    with get_db() as conn:
        try:
            cursor = conn.cursor()
            cursor.execute("DELETE FROM comments WHERE id = ?", (comment_id,))
            conn.commit()
            return cursor.rowcount
        except sqlite3.Error as e:
            print(f"댓글 삭제 오류: {e}")
            return 0

def delete_user_and_posts(user_id: int):
    """사용자와 관련된 모든 게시글 삭제 (CASCADE 동작 활용)"""
    with get_db() as conn:
        try:
            cursor = conn.cursor()
            

            cursor.execute("SELECT COUNT(*) FROM posts WHERE user_id = ?", (user_id,))
            post_count = cursor.fetchone()[0]

            cursor.execute("DELETE FROM users WHERE id = ?", (user_id,))
            user_deleted = cursor.rowcount
            
            conn.commit()
            return {
                "user_deleted": user_deleted,
                "posts_deleted_by_cascade": post_count
            }
        except sqlite3.Error as e:
            print(f"사용자 및 게시글 삭제 오류: {e}")
            return {"user_deleted": 0, "posts_deleted_by_cascade": 0}

#테스트!!
if __name__ == '__main__':
    print("--- [과제 3/4] SQLite 쿼리 테스트 시작 ---")
    
    # 데이터베이스 초기화
    import os
    if os.path.exists('intern.db'):
        os.remove('intern.db')
        print("기존 intern.db 파일을 삭제했습니다.")
    
    # database.py와 seed_data.py를 직접 임포트하여 초기화 및 데이터 삽입
    from app.database import create_tables
    from app.seed_data import seed_data
    
    create_tables()
    seed_data()
    print("-" * 30)

    # 1. 기본 조회
    all_users = get_all_users()
    print(f"[1] 모든 사용자 조회 (총 {len(all_users)}명): {all_users[0]['name']} 외 {len(all_users)-1}명")

    user_info = get_user_by_id(user_id=1)
    print(f"[2] ID 1 사용자 조회: {user_info['name']}, {user_info['email']}")

    # 2. 조건부 조회
    age_range_users = get_users_by_age_range(28, 32)
    print(f"[3] 나이 28~32세 사용자 조회 (총 {len(age_range_users)}명): {[u['name'] for u in age_range_users]}")

    search_result = search_posts_by_title("Git")
    print(f"[4] 제목 'Git' 검색 결과: {[p['title'] for p in search_result]}")

    # 3. JOIN 쿼리
    posts_info = get_posts_with_user_info()
    print(f"[5] 게시글과 작성자 정보 조회: 첫 번째 글 제목: '{posts_info[0]['title']}', 작성자: {posts_info[0]['user_name']}")

    post_with_comments = get_post_with_comments(post_id=3)
    print(f"[6] 게시글 ID 3과 댓글 조회 (댓글 수: {len(post_with_comments['comments'])}): {post_with_comments['comments'][0]['comment']}")

    # 4. 집계 함수
    post_counts = get_user_post_count()
    print(f"[7] 사용자별 게시글 수 (TOP 3): {post_counts[0]['name']} ({post_counts[0]['post_count']}개), {post_counts[1]['name']} ({post_counts[1]['post_count']}개)")

    popular_posts = get_popular_posts()
    print(f"[8] 댓글 많은 게시글 TOP 5: {[p['title'] + ' (' + str(p['comment_count']) + '개)' for p in popular_posts]}")
    print("-" * 30)

    # 5. UPDATE 및 DELETE 테스트
    update_result = update_user_email(user_id=1, new_email="hong.new@example.com")
    print(f"[9] ID 1 이메일 업데이트 (성공: {bool(update_result)}). 새 이메일: {get_user_by_id(1)['email']}")

    update_post_result = update_post_content(post_id=1, new_title="수정된 제목: FastAPI 첫걸음", new_content="내용도 수정되었습니다.")
    print(f"[10] 게시글 ID 1 수정 (성공: {bool(update_post_result)}). 새 제목: {get_post_with_comments(1)['title']}")
    
    # 6. DELETE (CASCADE 포함)
    delete_comment_result = delete_comment(comment_id=1)
    print(f"[11] 댓글 ID 1 삭제 (성공: {bool(delete_comment_result)})")
    
    delete_user_result = delete_user_and_posts(user_id=1)
    print(f"[12] 사용자 ID 1 삭제 (CASCADE): 사용자 삭제: {delete_user_result['user_deleted']}, 연관 게시글 자동 삭제: {delete_user_result['posts_deleted_by_cascade']}")
    
    print("--- SQLite 쿼리 테스트 완료 ---")