import pytest

from fastapi.testclient import TestClient
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker

from app.db.base import Base
from app.services.event_service import EventService
from app.services.sale_service import SaleService
from app.schemas.event import EventCreate
from app.schemas.sale import SaleCreate
from app.main import app
from app.core.config import get_settings


def get_inmemory_session():
    engine = create_engine("sqlite:///:memory:", connect_args={"check_same_thread": False})
    Base.metadata.create_all(bind=engine)
    SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)
    return SessionLocal()


def test_event_service_create_and_list():
    db = get_inmemory_session()
    svc = EventService(db)
    payload = EventCreate(name="T01", description="d", event_date="2026-06-01", total_seats=5)
    e = svc.create_event(payload)
    assert e.id == 1
    events = svc.list_events()
    assert len(events) == 1
    db.close()


def test_sale_service_overbooking_and_create():
    db = get_inmemory_session()
    es = EventService(db)
    ss = SaleService(db)

    ev = es.create_event(EventCreate(name="T02", description=None, event_date="2026-07-01", total_seats=2))
    # create valid sale
    sale = ss.create_sale(SaleCreate(event_id=ev.id, quantity=1))
    assert sale.id == 1
    # overbook
    with pytest.raises(Exception):
        ss.create_sale(SaleCreate(event_id=ev.id, quantity=5))
    db.close()


def test_api_create_event_and_sale():
    client = TestClient(app)
    # create event using legacy X-Admin-Token header (take value from settings)
    event_payload = {"name": "API Event", "description": "api", "event_date": "2026-08-01", "total_seats": 10}
    settings = get_settings()
    headers = {"X-Admin-Token": settings.admin_token}
    r = client.post("/events", json=event_payload, headers=headers)
    assert r.status_code == 201
    data = r.json()
    event_id = data["id"]

    # create sale for that event
    sale_payload = {"event_id": event_id, "quantity": 2}
    r2 = client.post("/sales", json=sale_payload, headers=headers)
    assert r2.status_code == 201
