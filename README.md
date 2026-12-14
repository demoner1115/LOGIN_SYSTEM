#소개
LOGIN_SYSTEM은 Python과 FastAPI를 기반으로 개발한 사용자 인증 시스템입니다.

사용자 등록 및 로그인 기능을 구현하고, JWT 기반 토큰 인증과 비밀번호 해싱을 통해 안전한 인증 환경을 구축하는 것을 목표로 합니다.

#LOGIN_SYSTEM 서버 실행 명령어

```powershell
python -m uvicorn main:app --reload
```

- `main:app` → main.py 안의 FastAPI 인스턴스
- `--reload` → 코드 수정 시 서버 자동 재시작

# 접속 주소

- 서버: http://127.0.0.1:8000
- Swagger API 문서: http://127.0.0.1:8000/docs

# 서버 종료

```powershell
Ctrl + C
```

# 실행 전 확인

현재 터미널 위치가 INTRA_SYSTEM 프로젝트 폴더인지 확인할 것.
