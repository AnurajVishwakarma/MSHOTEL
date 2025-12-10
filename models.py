from flask_sqlalchemy import SQLAlchemy
from datetime import datetime

db = SQLAlchemy()

class Room(db.Model):
    __tablename__ = "rooms"

    id = db.Column(db.Integer, primary_key=True)
    number = db.Column(db.String(10), unique=True, nullable=False)
    type = db.Column(db.String(50), nullable=False)            # e.g., Single, Double, Suite
    price_per_night = db.Column(db.Float, nullable=False)
    status = db.Column(db.String(20), default="Available")     # Available, Occupied, Maintenance

    def __repr__(self):
        return f"<Room {self.number}>"

class Guest(db.Model):
    __tablename__ = "guests"

    id = db.Column(db.Integer, primary_key=True)
    full_name = db.Column(db.String(100), nullable=False)
    email = db.Column(db.String(120), unique=True, nullable=False)
    phone = db.Column(db.String(20), nullable=False)

    def __repr__(self):
        return f"<Guest {self.full_name}>"

class Booking(db.Model):
    __tablename__ = "bookings"

    id = db.Column(db.Integer, primary_key=True)
    room_id = db.Column(db.Integer, db.ForeignKey("rooms.id"), nullable=False)
    guest_id = db.Column(db.Integer, db.ForeignKey("guests.id"), nullable=False)
    check_in = db.Column(db.Date, nullable=False)
    check_out = db.Column(db.Date, nullable=False)
    status = db.Column(db.String(20), default="Confirmed")  # Confirmed, Checked-in, Completed, Cancelled
    created_at = db.Column(db.DateTime, default=datetime.utcnow)

    room = db.relationship("Room", backref="bookings")
    guest = db.relationship("Guest", backref="bookings")

    def __repr__(self):
        return f"<Booking {self.id} - Room {self.room_id}>"
