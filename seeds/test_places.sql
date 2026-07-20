TRUNCATE TABLE places RESTART IDENTITY CASCADE;

INSERT INTO places (era, place_description, price, available_from, available_to, place_owner)
VALUES (1900, 'test description', 200, '1900-01-15', '1900-01-16', 1), 
(1800, 'test description 1', 100, '1800-03-20', '1800-03-21', 1);
