"""Simple login API — validates credentials stored in a plain text file.

Run with:  uvicorn main:app --port 8001

(8000 is left free — something else on this machine already uses it.)
"""

from pathlib import Path

from fastapi import FastAPI, Response
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel

app = FastAPI(title="login-backend")

# Lets the Vite dev server (any local port) call this API.
# Tighten allow_origins before deploying anywhere shared.
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)

# Credentials file sits next to this script.
CREDENTIALS_FILE = Path(__file__).with_name("credentials.txt")


class LoginRequest(BaseModel):
    email: str
    password: str


class LoginResponse(BaseModel):
    success: bool
    message: str
    email: str | None = None


def load_entries() -> dict[str, str]:
    """Read `email:password` lines from the credentials file.

    The file is re-read on every login, so edits apply without a restart.
    `utf-8-sig` tolerates the UTF-8 BOM some editors write, which would
    otherwise break the first entry.
    """
    entries: dict[str, str] = {}
    if not CREDENTIALS_FILE.is_file():
        return entries

    for raw_line in CREDENTIALS_FILE.read_text(encoding="utf-8-sig").splitlines():
        line = raw_line.strip()
        if not line or line.startswith("#"):
            continue

        # Split on the FIRST ':' so passwords may contain colons.
        separator = line.find(":")
        if separator <= 0 or separator == len(line) - 1:
            continue

        email = line[:separator].strip().lower()
        password = line[separator + 1:].strip()
        entries[email] = password

    return entries


@app.get("/api/health")
def health() -> dict[str, str]:
    return {"status": "UP"}


@app.post("/api/login", response_model=LoginResponse)
def login(payload: LoginRequest, response: Response) -> LoginResponse:
    email = payload.email.strip()
    stored = load_entries().get(email.lower())

    if stored is not None and stored == payload.password:
        return LoginResponse(success=True, message="Login successful", email=email)

    response.status_code = 401
    return LoginResponse(success=False, message="Invalid email or password")
