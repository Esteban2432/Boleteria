from fastapi import HTTPException, status
from sqlalchemy.orm import Session

from app.models.event import Event
from app.schemas.event import EventCreate, EventRead


class EventService:
    def __init__(self, db: Session) -> None:
        self.db = db

    def list_events(self) -> list[EventRead]:
        events = self.db.query(Event).order_by(Event.event_date.asc(), Event.id.asc()).all()
        return [self._to_read_model(event) for event in events]

    def create_event(self, payload: EventCreate) -> EventRead:
        event = Event(
            name=payload.name,
            description=payload.description,
            event_date=payload.event_date,
            total_seats=payload.total_seats,
            sold_seats=0,
        )
        self.db.add(event)
        self.db.commit()
        self.db.refresh(event)
        return self._to_read_model(event)

    def get_event_or_404(self, event_id: int) -> Event:
        event = self.db.query(Event).filter(Event.id == event_id).first()
        if event is None:
            raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Event not found")
        return event

    def reserve_seats(self, event_id: int, quantity: int) -> Event:
        event = self.get_event_or_404(event_id)
        if event.sold_seats + quantity > event.total_seats:
            raise HTTPException(status_code=status.HTTP_409_CONFLICT, detail="Not enough seats available")

        event.sold_seats += quantity
        self.db.add(event)
        self.db.commit()
        self.db.refresh(event)
        return event

    @staticmethod
    def _to_read_model(event: Event) -> EventRead:
        remaining_seats = event.total_seats - event.sold_seats
        return EventRead.model_validate({**event.__dict__, "remaining_seats": remaining_seats})
