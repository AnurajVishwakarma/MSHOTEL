from flask import Flask, render_template, request, redirect, url_for, flash
from config import Config
from models import db, Room, Guest, Booking
from datetime import datetime

def create_app():
    app = Flask(__name__, instance_relative_config=True)
    app.config.from_object(Config)

    db.init_app(app)

    # Create DB tables on first run
    with app.app_context():
        db.create_all()

    # ---------- ROUTES ----------

    @app.route("/")
    def index():
        total_rooms = Room.query.count()
        total_bookings = Booking.query.count()
        total_guests = Guest.query.count()
        recent_bookings = Booking.query.order_by(Booking.created_at.desc()).limit(5).all()
        return render_template(
            "index.html",
            total_rooms=total_rooms,
            total_bookings=total_bookings,
            total_guests=total_guests,
            recent_bookings=recent_bookings,
        )

    # ----- Rooms -----

    @app.route("/rooms")
    def rooms():
        all_rooms = Room.query.all()
        return render_template("rooms.html", rooms=all_rooms)

    @app.route("/rooms/add", methods=["GET", "POST"])
    def add_room():
        if request.method == "POST":
            number = request.form.get("number")
            room_type = request.form.get("type")
            price = request.form.get("price")

            if not number or not room_type or not price:
                flash("All fields are required", "danger")
                return redirect(url_for("add_room"))

            room = Room(
                number=number,
                type=room_type,
                price_per_night=float(price),
            )
            db.session.add(room)
            db.session.commit()
            flash("Room added successfully", "success")
            return redirect(url_for("rooms"))

        return render_template("add_room.html")

    # ----- Guests -----

    @app.route("/guests")
    def guests():
        all_guests = Guest.query.all()
        return render_template("guests.html", guests=all_guests)

    @app.route("/guests/add", methods=["GET", "POST"])
    def add_guest():
        if request.method == "POST":
            full_name = request.form.get("full_name")
            email = request.form.get("email")
            phone = request.form.get("phone")

            if not full_name or not email or not phone:
                flash("All fields are required", "danger")
                return redirect(url_for("add_guest"))

            guest = Guest(full_name=full_name, email=email, phone=phone)
            db.session.add(guest)
            db.session.commit()
            flash("Guest added successfully", "success")
            return redirect(url_for("guests"))

        return render_template("add_guest.html")

    # ----- Bookings -----

    @app.route("/bookings")
    def bookings():
        all_bookings = Booking.query.order_by(Booking.created_at.desc()).all()
        return render_template("bookings.html", bookings=all_bookings)

    @app.route("/bookings/add", methods=["GET", "POST"])
    def add_booking():
        rooms = Room.query.all()
        guests = Guest.query.all()

        if request.method == "POST":
            room_id = request.form.get("room_id")
            guest_id = request.form.get("guest_id")
            check_in = request.form.get("check_in")
            check_out = request.form.get("check_out")

            if not room_id or not guest_id or not check_in or not check_out:
                flash("All fields are required", "danger")
                return redirect(url_for("add_booking"))

            booking = Booking(
                room_id=int(room_id),
                guest_id=int(guest_id),
                check_in=datetime.strptime(check_in, "%Y-%m-%d").date(),
                check_out=datetime.strptime(check_out, "%Y-%m-%d").date(),
            )
            db.session.add(booking)
            db.session.commit()
            flash("Booking created successfully", "success")
            return redirect(url_for("bookings"))

        return render_template("add_booking.html", rooms=rooms, guests=guests)

    return app

if __name__ == "__main__":
    app = create_app()
    app.run(debug=True)
