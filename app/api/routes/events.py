from fastapi import APIRouter, Depends, status
from sqlalchemy.orm import Session

from app.api.deps import get_db
from app.core.security import require_admin_token
from app.schemas.event import EventCreate, EventRead
from app.services.event_service import EventService

router = APIRouter(prefix="/events", tags=["events"])


@router.get("", response_model=list[EventRead])
def list_events(db: Session = Depends(get_db)) -> list[EventRead]:
    service = EventService(db)
    return service.list_events()


@router.post("", response_model=EventRead, status_code=status.HTTP_201_CREATED, dependencies=[Depends(require_admin_token)])
def create_event(payload: EventCreate, db: Session = Depends(get_db)) -> EventRead:
    service = EventService(db)
    return service.create_event(payload)


@router.get("/{event_id}", response_model=EventRead)
def get_event(event_id: int, db: Session = Depends(get_db)) -> EventRead:
    service = EventService(db)
    event = service.get_event_or_404(event_id)
    return service._to_read_model(event)
