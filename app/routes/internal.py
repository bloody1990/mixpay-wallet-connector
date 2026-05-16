from uuid import UUID
from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.auth.deps import require_auth
from app.db.models import WalletConnection, get_db

router = APIRouter()


@router.get("/internal/connections/count")
def connection_count(client_id: str, db: Session = Depends(get_db), _=Depends(require_auth)):
    n = db.query(WalletConnection).filter(WalletConnection.client_id == UUID(client_id)).count()
    return {"clientId": client_id, "count": n}


@router.get("/internal/health-detail")
def health_detail():
    return {"service": "mixpay-wallet-connector", "store": "sqlalchemy"}
