import os
import secrets
from typing import Optional

from fastapi import Depends, FastAPI, HTTPException, status
from fastapi.responses import HTMLResponse
from fastapi.security import HTTPBasic, HTTPBasicCredentials

app = FastAPI(title="FoodTracker MVP")
security = HTTPBasic(auto_error=False)


def require_auth(
    credentials: Optional[HTTPBasicCredentials] = Depends(security),
) -> None:
    """Enforce HTTP Basic Auth when APP_PASSWORD is configured."""
    expected_password = os.getenv("APP_PASSWORD")
    if not expected_password:
        return

    expected_username = os.getenv("APP_USERNAME", "user")
    if credentials is None:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Authentication required",
            headers={"WWW-Authenticate": 'Basic realm="FoodTracker"'},
        )

    username_ok = secrets.compare_digest(credentials.username, expected_username)
    password_ok = secrets.compare_digest(credentials.password, expected_password)
    if not (username_ok and password_ok):
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Invalid credentials",
            headers={"WWW-Authenticate": 'Basic realm="FoodTracker"'},
        )


HOME_HTML = """<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8" />
  <meta name="viewport" content="width=device-width, initial-scale=1.0" />
  <title>FoodTracker</title>
  <style>
    :root {
      color-scheme: light dark;
    }
    body {
      margin: 0;
      min-height: 100dvh;
      display: grid;
      place-items: center;
      font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, sans-serif;
      padding: 1.5rem;
      box-sizing: border-box;
    }
    main {
      text-align: center;
    }
    h1 {
      font-size: clamp(2rem, 6vw, 3rem);
      margin: 0;
    }
  </style>
</head>
<body>
  <main>
    <h1>Hello World</h1>
  </main>
</body>
</html>
"""


@app.get("/", response_class=HTMLResponse, dependencies=[Depends(require_auth)])
def read_root() -> str:
    """Serve the mobile-friendly MVP landing page."""
    return HOME_HTML


@app.get("/api/health")
def health_check() -> dict[str, str]:
    """Return service health status."""
    return {"status": "ok"}
