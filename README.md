### Lab 1: Repository 생성 및 Clone
### Lab 2: Commit과 Push
### Lab 3: Branch 생성 및 관리
### Lab 4: Pull Request 생성 및 Merge

## 🎯 실습 완료 체크리스트
- [x] Lab 1: Repository Clone 완료
- [x] Lab 2: 첫 Commit과 Push 완료
- [x] Lab 3: Branch 생성 및 Push 완료
- [x] Lab 4: Pull Request Merge 완료

---

## 🚀 FastAPI 실습 과제

### 과제 목표
FastAPI를 사용하여 간단한 RESTful API 서버를 구축하고, 기본적인 CRUD 작업을 구현합니다.

### 환경 설정
```bash
# FastAPI 및 필요한 패키지 설치
pip install fastapi uvicorn pydantic
```

### 과제 1: Hello World API
**목표**: 기본적인 FastAPI 애플리케이션 생성

`app/main.py`에 다음 기능을 구현하세요:
- `/` 경로에 GET 요청 시 `{"message": "Hello World"}` 반환
- `/health` 경로에 GET 요청 시 서버 상태 확인

**실행 방법**:
```bash
uvicorn app.main:app --reload
```

### 과제 2: 사용자 관리 API
**목표**: 메모리 기반 사용자 CRUD API 구현

다음 엔드포인트를 구현하세요:

1. **사용자 조회** (GET `/users`)
   - 모든 사용자 목록 반환

2. **사용자 상세 조회** (GET `/users/{user_id}`)
   - 특정 사용자 정보 반환
   - 사용자가 없을 경우 404 에러 반환

3. **사용자 생성** (POST `/users`)
   - 요청 본문: `{"name": "홍길동", "email": "hong@example.com", "age": 25}`
   - 생성된 사용자 정보 반환

4. **사용자 수정** (PUT `/users/{user_id}`)
   - 사용자 정보 업데이트
   - 사용자가 없을 경우 404 에러 반환

5. **사용자 삭제** (DELETE `/users/{user_id}`)
   - 사용자 삭제
   - 삭제 성공 메시지 반환

**데이터 모델 (Pydantic)**:
```python
from pydantic import BaseModel, EmailStr

class User(BaseModel):
    id: int
    name: str
    email: str
    age: int

class UserCreate(BaseModel):
    name: str
    email: str
    age: int
```

### 과제 3: 쿼리 파라미터 및 유효성 검사
**목표**: 쿼리 파라미터를 사용한 필터링 및 데이터 유효성 검사

추가 기능:
1. **사용자 검색** (GET `/users?name=홍길동&min_age=20`)
   - 이름과 최소 나이로 사용자 필터링

2. **유효성 검사**
   - 나이는 0보다 크고 150보다 작아야 함
   - 이메일 형식 검증
   - 이름은 최소 2자 이상

### 과제 4: 에러 처리 및 문서화
**목표**: 적절한 HTTP 상태 코드 사용 및 API 문서 작성

1. **에러 처리**
   - 404: 리소스를 찾을 수 없음
   - 400: 잘못된 요청
   - 422: 유효성 검사 실패

2. **API 문서**
   - 각 엔드포인트에 설명 추가 (`description`, `summary`)
   - 응답 모델 정의
   - 자동 생성되는 문서 확인: `http://localhost:8000/docs`

### 제출 방법
1. `app/main.py`에 코드 작성
2. Git commit 및 push
3. Pull Request 생성
4. API 테스트 스크린샷 또는 결과를 PR 설명에 추가

### 평가 기준
- [ ] 모든 엔드포인트가 정상 작동
- [ ] Pydantic 모델을 사용한 데이터 유효성 검사
- [ ] 적절한 HTTP 상태 코드 사용
- [ ] 코드 가독성 및 구조
- [ ] API 문서화 (Swagger UI에서 확인 가능)

### 참고 자료
- [FastAPI 공식 문서](https://fastapi.tiangolo.com/)
- [Pydantic 문서](https://docs.pydantic.dev/)
- [HTTP 상태 코드](https://developer.mozilla.org/ko/docs/Web/HTTP/Status)

---

## 💾 SQLite 데이터베이스 실습 과제

### 과제 목표
SQLite 데이터베이스를 사용하여 테이블 생성, 데이터 조작(CRUD), 쿼리 작성 방법을 학습합니다.

### 환경 설정
```bash
# SQLite는 Python 기본 라이브러리에 포함되어 있습니다
# 추가 설치 필요 없음

# (선택) SQLite 브라우저 도구 설치
# https://sqlitebrowser.org/
```

### 과제 1: 데이터베이스 및 테이블 생성
**목표**: SQLite 데이터베이스 파일 생성 및 기본 테이블 설계

`app/database.py` 파일을 생성하고 다음을 구현하세요:

1. **데이터베이스 연결**
   - `intern.db` 파일로 SQLite 데이터베이스 생성
   - 연결 객체 및 커서 생성

2. **테이블 생성** (최소 3개 이상)
   
   **users 테이블**:
   ```sql
   CREATE TABLE users (
       id INTEGER PRIMARY KEY AUTOINCREMENT,
       name TEXT NOT NULL,
       email TEXT UNIQUE NOT NULL,
       age INTEGER,
       created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
   );
   ```

   **posts 테이블**:
   ```sql
   CREATE TABLE posts (
       id INTEGER PRIMARY KEY AUTOINCREMENT,
       user_id INTEGER NOT NULL,
       title TEXT NOT NULL,
       content TEXT,
       created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
       FOREIGN KEY (user_id) REFERENCES users(id)
   );
   ```

   **comments 테이블**:
   ```sql
   CREATE TABLE comments (
       id INTEGER PRIMARY KEY AUTOINCREMENT,
       post_id INTEGER NOT NULL,
       user_id INTEGER NOT NULL,
       comment TEXT NOT NULL,
       created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
       FOREIGN KEY (post_id) REFERENCES posts(id),
       FOREIGN KEY (user_id) REFERENCES users(id)
   );
   ```

### 과제 2: 데이터 삽입 (INSERT)
**목표**: 각 테이블에 샘플 데이터 추가

`app/seed_data.py` 파일을 생성하고 다음 데이터를 삽입하세요:

1. **사용자 데이터** (최소 5명)
   ```python
   users_data = [
       ("홍길동", "hong@example.com", 25),
       ("김철수", "kim@example.com", 30),
       ("이영희", "lee@example.com", 28),
       ("박민수", "park@example.com", 35),
       ("정수진", "jung@example.com", 27)
   ]
   ```

2. **게시글 데이터** (최소 10개)
   - 각 사용자가 2개 이상의 게시글 작성

3. **댓글 데이터** (최소 15개)
   - 각 게시글에 1~3개의 댓글 추가

**구현 요구사항**:
- `executemany()` 메서드를 사용하여 효율적으로 삽입
- 트랜잭션 처리 (commit/rollback)
- 예외 처리 구현

### 과제 3: 데이터 조회 (SELECT)
**목표**: 다양한 조회 쿼리 작성

`app/queries.py` 파일을 생성하고 다음 함수들을 구현하세요:

1. **기본 조회**
   ```python
   def get_all_users():
       """모든 사용자 조회"""
       pass

   def get_user_by_id(user_id):
       """특정 사용자 조회"""
       pass
   ```

2. **조건부 조회**
   ```python
   def get_users_by_age_range(min_age, max_age):
       """나이 범위로 사용자 검색"""
       pass

   def search_posts_by_title(keyword):
       """제목에 키워드가 포함된 게시글 검색"""
       pass
   ```

3. **JOIN 쿼리**
   ```python
   def get_posts_with_user_info():
       """게시글과 작성자 정보 함께 조회"""
       # SELECT posts.*, users.name, users.email
       # FROM posts JOIN users ON posts.user_id = users.id
       pass

   def get_post_with_comments(post_id):
       """특정 게시글과 모든 댓글 조회"""
       pass
   ```

4. **집계 함수**
   ```python
   def get_user_post_count():
       """각 사용자별 게시글 수"""
       # SELECT users.name, COUNT(posts.id) as post_count
       # FROM users LEFT JOIN posts ON users.id = posts.user_id
       # GROUP BY users.id
       pass

   def get_popular_posts():
       """댓글이 가장 많은 게시글 TOP 5"""
       pass
   ```

### 과제 4: 데이터 수정 및 삭제 (UPDATE & DELETE)
**목표**: 데이터 업데이트 및 삭제 작업 구현

다음 함수들을 `app/queries.py`에 추가하세요:

1. **UPDATE 작업**
   ```python
   def update_user_email(user_id, new_email):
       """사용자 이메일 업데이트"""
       pass

   def update_post_content(post_id, new_title, new_content):
       """게시글 수정"""
       pass
   ```

2. **DELETE 작업**
   ```python
   def delete_comment(comment_id):
       """댓글 삭제"""
       pass

   def delete_user_and_posts(user_id):
       """사용자와 관련된 모든 게시글 삭제"""
       # CASCADE 동작 고려
       pass
   ```

### 과제 5: FastAPI와 SQLite 통합
**목표**: FastAPI 애플리케이션에 SQLite 데이터베이스 연결

`app/main.py`를 수정하여 메모리 기반에서 SQLite 기반으로 전환:

1. **데이터베이스 연결 관리**
   ```python
   from contextlib import contextmanager
   
   @contextmanager
   def get_db():
       """데이터베이스 연결 컨텍스트 매니저"""
       conn = sqlite3.connect('intern.db')
       conn.row_factory = sqlite3.Row  # 딕셔너리 형태로 결과 반환
       try:
           yield conn
       finally:
           conn.close()
   ```

2. **API 엔드포인트 수정**
   - 모든 CRUD 엔드포인트를 SQLite 기반으로 변경
   - GET `/users` - 데이터베이스에서 사용자 목록 조회
   - POST `/users` - 데이터베이스에 사용자 추가
   - GET `/posts` - 게시글 목록 조회
   - GET `/posts/{post_id}/comments` - 게시글의 댓글 조회

### 제출 방법
1. 다음 파일들을 생성/수정:
   - `app/database.py` - 데이터베이스 설정 및 테이블 생성
   - `app/seed_data.py` - 샘플 데이터 삽입
   - `app/queries.py` - 쿼리 함수들
   - `app/main.py` - FastAPI와 SQLite 통합
2. `intern.db` 파일은 `.gitignore`에 포함 (이미 추가됨)
3. Git commit 및 push
4. Pull Request 생성
5. 주요 쿼리 결과 스크린샷을 PR 설명에 추가

### 참고 자료
- [SQLite 공식 문서](https://www.sqlite.org/docs.html)
- [Python sqlite3 모듈](https://docs.python.org/3/library/sqlite3.html)
- [SQL 튜토리얼](https://www.w3schools.com/sql/)
- [DB Browser for SQLite](https://sqlitebrowser.org/)

