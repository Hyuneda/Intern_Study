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

