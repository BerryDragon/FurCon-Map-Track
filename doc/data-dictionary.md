# Data Dictionary

## Table: conventions

| Column | Type | Nullable | Default | Description | Constraints |
|--------|------|----------|---------|-------------|-------------|
| convention_id | INTEGER | No | Auto-increment | Unique identifier for each convention | PRIMARY KEY |
| name | TEXT | No | None | Name of the convention | NOT NULL |
| city | TEXT | No | None | City where convention is held | NOT NULL |
| state | TEXT | No | None | State where convention is held | NOT NULL |
| start_date | DATE | No | None | Convention start date | NOT NULL |
| end_date | DATE | No | None | Convention end date | NOT NULL |
| latitude | REAL | No | None | Latitude coordinate of venue | NOT NULL |
| longitude | REAL | No | None | Longitude coordinate of venue | NOT NULL |
| popularity_rank | INTEGER | Yes | NULL | Ranking based on popularity | None |
| last_year_attendance | INTEGER | Yes | NULL | Number of attendees from previous year | None |
| description | TEXT | Yes | NULL | Brief description of the convention | None |
| website_url | TEXT | Yes | NULL | Official convention website | None |

**Indexes:** PRIMARY KEY on convention_id

------

## Table: map_markers

**Purpose:** Stores map marker data for displaying conventions on the interactive map.

| Column | Type | Nullable | Default | Description | Constraints |
|--------|------|----------|---------|-------------|-------------|
| marker_id | INTEGER | No | Auto-increment | Unique identifier for each marker | PRIMARY KEY |
| convention_id | INTEGER | No | None | References the convention this marker represents | FOREIGN KEY -> conventions.convention_id, NOT NULL |
| lat | REAL | No | None | Latitude of marker position | NOT NULL |
| lon | REAL | No | None | Longitude of marker position | NOT NULL |
| icon_type | TEXT | Yes | 'pawprint' | Type of icon to display | None |

**Indexes:** PRIMARY KEY on marker_id, FOREIGN KEY on convention_id

------

## Table: hotels

**Purpose:** Stores nearby hotel information for each convention.

| Column | Type | Nullable | Default | Description | Constraints |
|--------|------|----------|---------|-------------|-------------|
| hotel_id | INTEGER | No | Auto-increment | Unique identifier for each hotel | PRIMARY KEY |
| convention_id | INTEGER | No | None | References the convention this hotel is near | FOREIGN KEY -> conventions.convention_id, NOT NULL |
| name | TEXT | No | None | Name of the hotel | NOT NULL |
| nightly_rate | REAL | Yes | NULL | Average nightly rate in USD | None |
| distance_to_venue | REAL | Yes | NULL | Distance from hotel to convention in miles | None |

**Indexes:** PRIMARY KEY on hotel_id, FOREIGN KEY on convention_id

------

## Table: travel_estimates

**Purpose:** Stores estimated travel costs and distances for conventions.

| Column | Type | Nullable | Default | Description | Constraints |
|--------|------|----------|---------|-------------|-------------|
| estimate_id | INTEGER | No | Auto-increment | Unique identifier for each estimate | PRIMARY KEY |
| convention_id | INTEGER | No | None | References the convention | FOREIGN KEY -> conventions.convention_id, NOT NULL |
| estimate_type | TEXT | No | None | Type of travel (e.g., 'drive' or 'flight') | NOT NULL, CHECK (estimate_type IN ('drive', 'flight')) |
| cost | REAL | Yes | NULL | Estimated cost in USD | None |
| distance_miles | REAL | Yes | NULL | Distance in miles (for driving estimates) | None |

**Indexes:** PRIMARY KEY on estimate_id, FOREIGN KEY on convention_id

------

## Small Summary to support 

- **conventions → map_markers:** 1 to 1 (one convention has one marker, making it simple)
- **conventions → hotels:** 1 to many (one convention can have multiple nearby hotels, thus using the crows feet on my ERD)
- **conventions → travel_estimates:** 1 to many (one convention can have multiple travel estimates, Driving and Travel)
