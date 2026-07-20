DROP TABLE IF EXISTS bookings, places, users;
DROP SEQUENCE IF EXISTS bookings_id_seq, places_id_seq, users_id_seq;

CREATE TABLE users (
    user_id SERIAL PRIMARY KEY,
    username VARCHAR(255) UNIQUE NOT NULL
);

CREATE TABLE places (
    place_id SERIAL PRIMARY KEY,
    era INTEGER,
    place_description TEXT,
    price INTEGER,
    available_from DATE,
    available_to DATE,
    place_owner INTEGER,
    CONSTRAINT fk_place_user_id
        FOREIGN KEY (place_owner)
        REFERENCES users(user_id)
        ON DELETE CASCADE
);

CREATE TABLE bookings (
    booking_id SERIAL PRIMARY KEY,
    place_in_time INTEGER,
    booker INTEGER,
    booked BOOLEAN DEFAULT false,
    booking_date DATE,
    CONSTRAINT fk_booking_place_id
        FOREIGN KEY (place_in_time)
        REFERENCES places(place_id)
        ON DELETE CASCADE,
    CONSTRAINT fk_booking_user_id
        FOREIGN KEY (booker)
        REFERENCES  users(user_id)
        ON DELETE CASCADE
);