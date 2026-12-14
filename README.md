# INTRA_SYSTEM 서버 실행 명령어

```powershell
python -m uvicorn main:app --reloadpython -m uvicorn main:app --reload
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