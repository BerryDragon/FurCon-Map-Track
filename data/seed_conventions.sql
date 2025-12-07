CREATE TABLE IF NOT EXISTS conventions (
    convention_id INTEGER PRIMARY KEY AUTOINCREMENT,
    name TEXT NOT NULL,
    city TEXT NOT NULL,
    state TEXT NOT NULL,
    start_date TEXT NOT NULL,
    end_date TEXT NOT NULL,
    latitude REAL NOT NULL,
    longitude REAL NOT NULL,
    popularity_rank INTEGER,
    last_year_attendance INTEGER,
    description TEXT,
    website_url TEXT
);
-- Yes I did have AI make this data for me, its too much to do it manually
    INSERT INTO conventions (name, city, state, start_date, end_date, latitude, longitude, popularity_rank, last_year_attendance, website_url) VALUES
('Anthrocon', 'Pittsburgh', 'PA', '2025-07-03', '2025-07-06', 40.4467, -80.0028, 1, 18357, 'https://anthrocon.org'),
('Furry Weekend Atlanta', 'Atlanta', 'GA', '2025-05-08', '2025-05-11', 33.7490, -84.3880, 2, 17736, 'https://furryweekend.com'),
('Midwest FurFest', 'Rosemont', 'IL', '2025-12-05', '2025-12-07', 41.9803, -87.8595, 3, 16800, 'https://furfest.org'),
('Megaplex', 'Orlando', 'FL', '2025-08-14', '2025-08-17', 28.3852, -81.4701, 4, 10038, 'https://megaplexcon.org'),
('Furry Fiesta', 'Dallas', 'TX', '2025-02-20', '2025-02-23', 32.7767, -96.7970, 5, 8650, 'https://furryfiesta.org'),
('Further Confusion', 'San Jose', 'CA', '2025-01-16', '2025-01-19', 37.3299, -121.8893, 6, 6499, 'https://furtherconfusion.org'),
('Eurofurence', 'Hamburg', 'Germany', '2025-09-17', '2025-09-20', 53.5511, 9.9937, 7, 6451, 'https://eurofurence.org'),
('Anthro New England', 'Boston', 'MA', '2025-01-17', '2025-01-19', 42.3601, -71.0589, 8, 5761, 'https://anthronewengland.com'),
('Another Furry Con', 'Ontario', 'CA', '2025-08-01', '2025-08-03', 34.0633, -117.6509, 9, 5642, 'https://anotherfurrycon.org'),
('NordicFuzzCon', 'Malmö', 'Sweden', '2025-02-13', '2025-02-16', 55.6050, 13.0038, 10, 5335, 'https://nordicfuzzcon.org'),
('DenFur', 'Denver', 'CO', '2025-10-23', '2025-10-26', 39.7392, -104.9903, 11, 4428, 'https://denfur.org'),
('Biggest Little Fur Con', 'Reno', 'NV', '2025-05-01', '2025-05-04', 39.5296, -119.8138, 12, 4127, 'https://blfc.org'),
('Furrydelphia', 'Philadelphia', 'PA', '2025-08-29', '2025-08-31', 39.9526, -75.1652, 13, 3777, 'https://furrydelphia.org'),
('Furnal Equinox', 'Toronto', 'ON', '2025-03-20', '2025-03-23', 43.6532, -79.3832, 14, 3690, 'https://furnalequinox.com'),
('Anthro Northwest', 'Seattle', 'WA', '2025-09-18', '2025-09-21', 47.6062, -122.3321, 15, 3312, 'https://anthronw.com'),
('Infurnity', 'Taichung', 'Taiwan', '2025-07-11', '2025-07-13', 24.1477, 120.6736, 16, 3251, 'https://infurnity.com'),
('ConFuzzled', 'Birmingham', 'UK', '2025-05-22', '2025-05-25', 52.4862, -1.8904, 17, 3124, 'https://confuzzled.org.uk'),
('Las Vegas Fur Con', 'Paradise', 'NV', '2025-04-17', '2025-04-20', 36.1699, -115.1398, 18, 3022, 'https://lvfc.org'),
('Furpocalypse', 'Stamford', 'CT', '2025-10-16', '2025-10-19', 41.0534, -73.5387, 19, 2845, 'https://furpocalypse.org'),
('Furry Migration', 'Minneapolis', 'MN', '2025-09-04', '2025-09-07', 44.9778, -93.2650, 20, 2801, 'https://furrymigration.org'),
('Furry Siesta', 'Dallas', 'TX', '2025-06-12', '2025-06-15', 32.7767, -96.7970, 21, 2744, 'https://furrysiesta.org'),
('Furlandia', 'Portland', 'OR', '2025-05-23', '2025-05-25', 45.5152, -122.6784, 22, 2724, 'https://furlandia.org'),
('Confuror', 'Guadalajara', 'Mexico', '2025-03-14', '2025-03-16', 20.6597, -103.3496, 23, 2635, 'https://confuror.org'),
('Kemocon', 'Gotemba', 'Japan', '2025-08-15', '2025-08-17', 35.3081, 138.9331, 24, 2633, 'https://kemocon.org'),
('Anthro Weekend Utah', 'Layton', 'UT', '2025-02-28', '2025-03-02', 41.0602, -111.9710, 25, 2601, 'https://anthroweekendutah.net');

CREATE INDEX IF NOT EXISTS idx_conventions_name ON conventions(name);
CREATE INDEX IF NOT EXISTS idx_conventions_city ON conventions(city);
CREATE INDEX IF NOT EXISTS idx_conventions_state ON conventions(state);