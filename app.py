import os
from flask import Flask, request, render_template, redirect, flash, url_for
from lib.database_connection import get_flask_database_connection
from lib.place_repository import PlaceRepository
from lib.place import Place
from lib.booking_repository import BookingRepository
from lib.booking import Booking
from lib.user_repository import UserRepository
from lib.user import User
from datetime import datetime
import re

# Create a new Flask app
app = Flask(__name__)
app.secret_key = "dev"

# == Your Routes Here ==

# GET /index
# Returns the homepage
# Try it:
#   ; open http://localhost:5001/index
@app.route('/', methods=['GET'])
def get_index():
    return render_template('index.html')

# ================= CREATE USER ROUTES ======================= #

@app.route('/users', methods=['GET'])
def load_create_user_form():
    return render_template('users.html')

@app.route('/users', methods=['POST'])
def submit_create_user_form():
    connection = get_flask_database_connection(app)
    UserRepository(connection).create(User(request.form['username']))
    return redirect('/index')

# ================= LIST NEW PLACES ROUTES ======================= #

@app.route('/places', methods=['GET'])
def get_places():
    connection = get_flask_database_connection(app)
    repository = PlaceRepository(connection)
    places = repository.all()
    return render_template('places.html', places=places)

@app.route('/places', methods=['POST'])
def create_place():
    connection = get_flask_database_connection(app)
    repository = PlaceRepository(connection)
    place = Place(
        request.form['era'],
        request.form['place_description'],
        request.form['price'],
        request.form['available_from'],
        request.form['available_to'],
        1
    )
    repository.create(place)
    return redirect('/places')

# ================= BOOKING PLACES ROUTES ======================= #

@app.route('/bookings', methods=['GET'])
def get_all_bookings():
    connection = get_flask_database_connection(app)
    place_repository = PlaceRepository(connection)
    places = place_repository.all()
    return render_template('bookings.html', places=places)

@app.route('/bookings', methods=['POST'])
def get_new_booking_page():
    return redirect(url_for('get_place_details_for_booking'))

# ================= NEW BOOKING ROUTES ======================= #

@app.route('/bookings/new/<int:place_id>', methods=['GET'])
def get_place_details_for_booking(place_id):
    db_connection = get_flask_database_connection(app)
    place_repo = PlaceRepository(db_connection)
    place = place_repo.find_by_place_id(place_id)
    return render_template('new_booking.html', place=place)

@app.route('/bookings/new', methods=['POST'])
def create_new_booking():
    db_connection = get_flask_database_connection(app)
    booking_repo = BookingRepository(db_connection)
    booking_details = request.form
    new_booking = Booking(
        place_in_time=booking_details["place_in_time"],
        booker=booking_details["booker"],
        booking_date=booking_details["booking_date"],
        booked=False
    )
    booking_date = datetime.fromisoformat(booking_details["booking_date"]).date()
    unavailable_dates = booking_repo.check_date_is_available(booking_details["place_in_time"])
    if booking_date in unavailable_dates:
        flash("Sorry, this date is no longer available.")
        return redirect(f"/bookings/new/{booking_details["place_in_time"]}")
    else:
        booking_repo.create(new_booking)
        flash("Booking pending confirmation")
        return redirect("/bookings")

# ================= UPDATE/APPROVE BOOKING ROUTES ======================= #

@app.route('/bookings/status', methods=['GET'])
def load_update_booking_form():
    connection = get_flask_database_connection(app)
    booking_repo = BookingRepository(connection)
    unconfirmed_bookings = booking_repo.get_all_outstanding_bookings()
    return render_template('update_booking.html', unconfirmed_bookings=unconfirmed_bookings)

@app.route('/bookings/status', methods=['POST'])
def confirm_selected_bookings():
    connection = get_flask_database_connection(app)
    booking_repository = BookingRepository(connection)
    booking_ids_to_confirm = request.form.getlist('booking_ids')
    bookings = {}
    actual_ids_to_confirm = []
    for booking in booking_ids_to_confirm:
        values = (booking).split()
        actual_ids_to_confirm.append(values[0][1:].strip(','))
        bookings[values[0][1:]] = {
            'era': values[1].strip(),
            'date': (values[2].strip(),values[3].strip(),values[4].strip())
        }

    seen_dates = []
    for x in bookings.values():
        if [x['era'],x['date']] in seen_dates:
            flash("Attempting to confirm two bookings for the same date, please retry.")
            return redirect('/bookings/status')
        else:
            seen_dates.append([x['era'],x['date']])

    for booking_id in actual_ids_to_confirm:
        booking_repository.mark_as_booked(booking_id)
    cancel_ids_to_confirm = request.form.getlist('cancel_ids')
    for cancel_id in cancel_ids_to_confirm:
        booking_repository.delete_booking(cancel_id)
    return redirect('/bookings/status')

# These lines start the server if you run this file directly
# They also start the server configured to use the test database
# if started in test mode.
if __name__ == '__main__':
    app.run(debug=True, port=int(os.environ.get('PORT', 5001)))
