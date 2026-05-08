from fastapi import APIRouter, Depends, status
from sqlalchemy.orm import Session

from app.api.deps import get_db
from app.core.security import require_admin_token
from app.schemas.sale import SaleCreate, SaleRead
from app.services.sale_service import SaleService

router = APIRouter(prefix="/sales", tags=["sales"])


@router.post("", response_model=SaleRead, status_code=status.HTTP_201_CREATED, dependencies=[Depends(require_admin_token)])
def create_sale(payload: SaleCreate, db: Session = Depends(get_db)) -> SaleRead:
    service = SaleService(db)
    return service.create_sale(payload)
