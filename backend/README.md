# Firewall Log Monitoring - Backend

FastAPI 기반 방화벽 로그 모니터링 백엔드 애플리케이션

## 기술 스택

- **Python 3.8+**
- **FastAPI**: 현대적인 비동기 웹 프레임워크
- **SQLAlchemy**: 비동기 ORM
- **SQLite**: 경량 데이터베이스
- **Pydantic**: 데이터 검증 및 설정 관리

## 설치 및 실행

### 1. 가상 환경 생성 및 활성화

**Windows:**
```bash
cd backend
python -m venv venv
venv\Scripts\activate
```

**Linux/Mac:**
```bash
cd backend
python -m venv venv
source venv/bin/activate
```

### 2. 의존성 설치

```bash
pip install -r requirements.txt
```

### 3. 환경 변수 설정

`.env.example` 파일을 `.env`로 복사하고 필요한 값을 설정합니다:

```bash
copy .env.example .env  # Windows
cp .env.example .env    # Linux/Mac
```

**중요:** `.env` 파일의 `SECRET_KEY`를 안전한 랜덤 값으로 변경하세요:

```python
# Python으로 안전한 SECRET_KEY 생성
import secrets
print(secrets.token_urlsafe(32))
```

### 4. 애플리케이션 실행

**개발 서버 (자동 리로드):**
```bash
uvicorn app.main:app --reload
```

**프로덕션 서버:**
```bash
uvicorn app.main:app --host 0.0.0.0 --port 8000
```

서버가 시작되면 다음 주소로 접근 가능합니다:
- API: `http://localhost:8000`
- Swagger UI 문서: `http://localhost:8000/docs`
- ReDoc 문서: `http://localhost:8000/redoc`

## 프로젝트 구조

```
backend/
├── app/
│   ├── __init__.py           # 애플리케이션 패키지
│   ├── main.py               # FastAPI 애플리케이션 엔트리포인트
│   ├── core/                 # 핵심 설정 및 유틸리티
│   │   ├── __init__.py
│   │   ├── config.py         # 환경 설정
│   │   └── database.py       # 데이터베이스 설정
│   ├── api/                  # API 라우터
│   │   └── __init__.py
│   ├── models/               # SQLAlchemy 모델
│   │   └── __init__.py
│   └── schemas/              # Pydantic 스키마
│       └── __init__.py
├── database/                 # SQLite 데이터베이스 파일
│   └── firewall_logs.db     (자동 생성)
├── .env                      # 환경 변수 (git에서 제외)
├── .env.example              # 환경 변수 템플릿
├── requirements.txt          # Python 의존성
└── README.md                 # 이 파일
```

## API 엔드포인트

### 기본 엔드포인트

- `GET /` - 루트 엔드포인트 (API 정보)
- `GET /health` - 헬스체크
- `GET /api/v1` - API v1 정보

### 향후 추가될 엔드포인트

- `POST /api/v1/users/register` - 사용자 등록
- `POST /api/v1/users/login` - 로그인
- `GET /api/v1/logs` - 로그 목록 조회
- `POST /api/v1/logs` - 로그 생성
- `GET /api/v1/logs/{id}` - 로그 상세 조회

## 개발 가이드

### 데이터베이스 마이그레이션

현재는 애플리케이션 시작 시 자동으로 테이블이 생성됩니다. 프로덕션 환경에서는 Alembic을 사용한 마이그레이션을 권장합니다.

### 새 모델 추가

1. `app/models/` 디렉토리에 모델 파일 생성
2. `Base` 클래스를 상속받아 SQLAlchemy 모델 정의
3. `app/models/__init__.py`에 import 추가

### 새 API 라우터 추가

1. `app/api/` 디렉토리에 라우터 파일 생성
2. `APIRouter` 인스턴스 생성 및 엔드포인트 정의
3. `app/main.py`에서 `app.include_router()` 호출

### 환경 변수 추가

1. `app/core/config.py`의 `Settings` 클래스에 필드 추가
2. `.env.example` 파일 업데이트
3. `.env` 파일에 실제 값 설정

## 테스트

```bash
# pytest 설치
pip install pytest pytest-asyncio httpx

# 테스트 실행
pytest
```

## 문제 해결

### PowerShell 실행 정책 오류

```powershell
Set-ExecutionPolicy -ExecutionPolicy RemoteSigned -Scope CurrentUser
```

### 포트 충돌

`.env` 파일에서 `PORT` 값을 변경하거나 다른 포트로 실행:
```bash
uvicorn app.main:app --port 8001
```

### 데이터베이스 초기화 오류

`database/` 디렉토리가 없으면 자동으로 생성됩니다. 수동으로 생성하려면:
```bash
mkdir database
```

## 라이선스

이 프로젝트는 교육 목적으로 작성되었습니다.
