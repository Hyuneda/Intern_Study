import sqlite3
from app.database import DATABASE_NAME

users_data = [
    ("홍길동", "hong@example.com", 25),
    ("김철수", "kim@example.com", 30),
    ("이영희", "lee@example.com", 28),
    ("박민수", "park@example.com", 35),
    ("정수진", "jung@example.com", 27)
]

posts_data = [
    (1, "파이썬 웹 개발 시작", "FostAPI로 웹 개발을 시작하는 방법에 대한 내용."),
    (1, "주말 등산 후기", "북한산 등산, 정상에서의 경치가 최고였습니다."),
    (2, "SQL 기본 문법 정리", "SELECT, INSERT, UPDATE, DELETE 쿼리 정리."),
    (2, "효율적인 코드 리뷰 방법", "생산성을 높이는 코드 리뷰 팁 공유."),
    (3, "데이터 분석 입문 가이드", "Pandas와 Matplotlib을 활용한 기초 분석."),
    (3, "최신 머신러닝 트렌드", "GenAI와 LLM의 발전 방향."),
    (4, "퇴근 후 자기계발 루틴", "매일 1시간씩 투자하는 법."),
    (4, "클라우드 서비스 비교", "AWS, Azure, GCP 장단점 분석."),
    (5, "맛집 탐방: 강남편", "요즘 핫한 강남 맛집 리스트."),
    (5, "초보자를 위한 Git 튜토리얼", "Git 기본 명령어 및 워크플로우 소개."),
]

comments_data = [
    (1, 2, "FastAPI 정말 좋죠! 비동기 처리도 편리하고."), # post 1 (홍길동 글) 에 user 2 (김철수) 댓글
    (1, 3, "저도 참고해서 시작해볼게요."), 
    (2, 4, "사진 보니까 저도 등산 가고 싶네요!"),
    (3, 1, "정리된 내용 감사합니다. 잘 활용하겠습니다."),
    (3, 5, "혹시 서브쿼리 관련 내용도 다뤄주실 수 있나요?"),
    (4, 3, "코드 리뷰는 항상 어렵네요. 팁 참고하겠습니다."),
    (5, 1, "데이터 분석은 정말 재미있습니다!"),
    (5, 4, "좋은 가이드 감사합니다."),
    (6, 2, "LLM은 정말 빠르게 발전하는 분야 같아요."),
    (7, 5, "루틴 공유 감사합니다. 꾸준함이 중요한 것 같아요."),
    (8, 1, "GCP의 강점은 무엇이라고 생각하시나요?"),
    (8, 2, "클라우드 비교 자료 유용합니다!"),
    (9, 3, "강남 맛집 정보 감사합니다! 꼭 가봐야겠어요."),
    (10, 4, "Git 초보자에게 딱 맞는 설명이네요."),
    (10, 1, "컨플릭트 해결 팁도 알려주세요."),
]

def seed_data():
    conn = None
    try:
        conn = sqlite3.connect(DATABASE_NAME)
        cursor = conn.cursor()

        cursor.execute("PRAGMA foreign_keys = ON;")

        cursor.executemany(
            "INSERT INTO users (name, email, age) VALUES (?, ?, ?)",
            users_data
        )
        print(f"사용자 {cursor.rowcount}명 삽입 완료.")

        cursor.executemany(
            "INSERT INTO posts (user_id, title, content) VALUES (?, ?, ?)",
            posts_data
        )
        print(f"게시글 {cursor.rowcount}개 삽입 완료.")

        cursor.executemany(
            "INSERT INTO comments (post_id, user_id, comment) VALUES (?, ?, ?)",
            comments_data
        )
        print(f"댓글 {cursor.rowcount}개 삽입 완료.")

        conn.commit()
        print("모든 샘플 데이터 삽입 및 커밋 완료.")

    except sqlite3.IntegrityError as e:
        print(f"데이터 무결성 오류 발생 (Rollback): {e}")
        if conn:
            conn.rollback()

    except sqlite3.Error as e:
        print(f"데이터베이스 오류 발생 (Rollback): {e}")
        if conn:
            conn.rollback()

    finally:
        if conn:
            conn.close()
    

    if __name__ == "__main__":    seed_data()