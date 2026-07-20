TRUNCATE TABLE bookings RESTART IDENTITY CASCADE;

-- INSERT INTO users (username)
-- VALUES
-- ('Test User'),
-- ('Second User');

-- INSERT INTO places (era, place_description, price, available_from, available_to, place_owner)
-- VALUES
-- (2045, 'A beautiful place', 20, '2026-01-01', '2026-12-31', 1),
-- (2015, 'Another beautiful place', 60, '2025-01-01', '2026-12-31', 2);

INSERT INTO bookings (place_in_time, booker, booking_date)
VALUES(1, 1, '1900-01-16');

INSERT INTO bookings (place_in_time, booker, booking_date, booked)
VALUES(1, 1, '1900-01-15', True);