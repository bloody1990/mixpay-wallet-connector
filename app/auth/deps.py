import os
from typing import Optional

import jwt
from fastapi import Depends, Header, HTTPException, status
from fastapi.security import HTTPAuthorizationCredentials, HTTPBearer

SERVICE_KEY = os.getenv("MIXPAY_SERVICE_KEY", "dev-wallet-key")
JWT_SECRET = os.getenv("MIXPAY_JWT_SECRET", "wallet-jwt-dev-secret-min-32-chars")
JWT_AUDIENCE = os.getenv("MIXPAY_JWT_AUDIENCE", "mixpay-internal")

bearer = HTTPBearer(auto_error=False)


def require_auth(
    x_mixpay_service_key: Optional[str] = Header(None),
    credentials: Optional[HTTPAuthorizationCredentials] = Depends(bearer),
) -> dict:
    if x_mixpay_service_key == SERVICE_KEY:
        return {"auth": "service"}

    if credentials and credentials.scheme.lower() == "bearer":
        try:
            payload = jwt.decode(
                credentials.credentials,
                JWT_SECRET,
                algorithms=["HS256"],
                audience=JWT_AUDIENCE,
                options={"verify_aud": False},
            )
            return {"auth": "jwt", "sub": payload.get("sub")}
        except jwt.PyJWTError as exc:
            raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail="Invalid JWT") from exc

    raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail="Authentication required")
