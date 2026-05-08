from fastapi import Header, HTTPException, status, Depends
from fastapi.security import HTTPAuthorizationCredentials, HTTPBearer

from app.core.auth import verify_access_token
from app.core.config import get_settings

bearer_scheme = HTTPBearer(auto_error=False)


def require_admin_token(x_admin_token: str | None = Header(default=None), credentials: HTTPAuthorizationCredentials | None = Depends(bearer_scheme)) -> None:  # type: ignore
    settings = get_settings()

    # Try Bearer token first
    if credentials and credentials.scheme.lower() == "bearer":
        token = credentials.credentials
        try:
            subject = verify_access_token(token)
            # Accept any valid token where subject matches admin username
            if subject == settings.admin_username:
                return
        except Exception:
            raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail="Invalid or expired token")

    # Fallback to legacy X-Admin-Token header
    if x_admin_token and x_admin_token == settings.admin_token:
        return

    raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail="Invalid admin credentials")
