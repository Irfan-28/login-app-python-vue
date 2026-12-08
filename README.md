# Login App — Python + Vue

A simple login page. FastAPI backend, Vue 3 frontend, credentials held in a
plain `.txt` file — no database.

**Repository:** <https://github.com/Irfan-28/login-app-python-vue>

```bash
git clone https://github.com/Irfan-28/login-app-python-vue.git
cd login-app-python-vue
```

```
login-app-python-vue/
├── backend/    FastAPI API   → http://localhost:8001
└── frontend/   Vue 3 + Vite  → http://localhost:5173
```

## Credentials file

`backend/credentials.txt` — one entry per line, `email:password`:

```
# comments and blank lines are ignored
admin@example.com:admin@123
john.doe@example.com:john@123
jane@example.com:jane@123
```

The file is re-read on **every login**, so you can add or change a user and
the change takes effect immediately — no restart needed. Emails match
case-insensitively, and a UTF-8 BOM from an editor is tolerated.

Seeded accounts:

| Email                | Password  |
|----------------------|-----------|
| admin@example.com    | admin@123 |
| john.doe@example.com | john@123  |
| jane@example.com     | jane@123  |

## Run it

**1. Backend** (needs Python 3.10+)

```powershell
cd backend
python -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
.\.venv\Scripts\python.exe -m uvicorn main:app --port 8001
```

**2. Frontend** (needs Node)

```powershell
cd frontend
npm install
npm run dev
```

Then open <http://localhost:5173>, enter any seeded email/password and click
**Login**. A green card with *Login Successful* appears on success; a red
message appears for bad credentials.

## API

`POST http://localhost:8001/api/login`

```json
{ "email": "admin@example.com", "password": "admin@123" }
```

- `200` → `{ "success": true,  "message": "Login successful", "email": "..." }`
- `401` → `{ "success": false, "message": "Invalid email or password", "email": null }`

`GET http://localhost:8001/api/health` → `{ "status": "UP" }`

## Notes

- **Port 8001, not 8000.** Two Python processes on this machine already hold
  port 8000, so the API uses 8001. Change `--port` in the run command and
  `API_URL` in `frontend/src/App.vue` together if you want a different one.
- CORS allows all origins for local development. Tighten `allow_origins` in
  `backend/main.py` before deploying anywhere shared.
- Passwords are stored in plain text, which only makes sense for this kind of
  demo. Real applications must hash passwords (bcrypt/argon2) and store them
  in a database.
