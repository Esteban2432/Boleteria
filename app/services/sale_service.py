from sqlalchemy.orm import Session

from app.models.sale import Sale
from app.schemas.sale import SaleCreate, SaleRead
from app.services.event_service import EventService


class SaleService:
    def __init__(self, db: Session) -> None:
        self.db = db
        self.event_service = EventService(db)

    def create_sale(self, payload: SaleCreate) -> SaleRead:
        self.event_service.reserve_seats(payload.event_id, payload.quantity)

        sale = Sale(event_id=payload.event_id, quantity=payload.quantity, status="sold")
        self.db.add(sale)
        self.db.commit()
        self.db.refresh(sale)
        return SaleRead.model_validate(sale)
