import json
import os
from sqlmodel import Session, select
from app.database import engine, create_db_and_tables
from app.models import Ticket

TICKETS_FILE = os.path.join(os.path.dirname(__file__), "sample_data", "tickets.json")

def seed_tickets():
    create_db_and_tables()
    with Session(engine) as session:
        existing = session.exec(select(Ticket)).first()
        if existing:
            print("Database already seeded. Skipping.")
            return

        with open(TICKETS_FILE, "r", encoding="utf-8") as f:
            tickets_data = json.load(f)

        for t in tickets_data:
            ticket = Ticket(
                customer_name=t["customer_name"],
                channel=t["channel"],
                language=t["language"],
                status=t["status"],
                transcript=t["transcript"]
            )
            session.add(ticket)

        session.commit()
        print(f"Seeded {len(tickets_data)} tickets successfully.")

if __name__ == "__main__":
    seed_tickets()