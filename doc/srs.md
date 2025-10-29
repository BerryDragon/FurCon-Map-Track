# The Software Requirements Specification 

## Scope
The Convention Map Tracker will be a web service that helps people find furry conventions around the country and plan their trips. The app shows convention details, how far they are from you, estimated travel costs for driving or flying, check around for nearby hotels, and how many people attended last year if that info is available. The system will use FastAPI for the backend API and will have a simple map-web interface like was the instructed technology for us to use.

## Stakeholders
- Convention attendees who use the app to search and plan trips
- Event organizers who provide event data and benefit from more visibility (Or just might data scrape for the data)
- Instructors and graders who evaluate the project
- Developers (me and anyone else who works on it later)
- Third party data providers for flight, hotel, and gas prices

## Assumptions
- Convention data (name, location, dates, attendance) is publicly available or can be scraped from convention websites
- Services (like OpenStreetMap) are free and accessible for address lookup
- Travel cost estimates can be calculated using distance formulas and average gas prices or flight APIs, possibly need to also scrap the data to stay up to date
- Convention location coordinates (latitude/longitude) But users will see miles or KM
-  We will not need to do a live deployment, just run locally so perhaps we can manufacture fake data for now
- Sample or mock data can be used if external APIs are unavailable like I stated
## Functional Requirements

**REQ-1:** The system should let users search for conventions by name, city, or date.

**REQ-2:** The system should show the convention location on an interactive map of the USA.

**REQ-3:** The system should calculate and display distance from the user's ENTERED location to the convention.

**REQ-4:** The system should estimate travel costs for driving (gas estimate) and provide a basic flight cost estimate, possibly from Google’s Flight API is available.

**REQ-5:** The system should list nearby hotels with nightly price estimates and distances as well (A lot of calculations here).

**REQ-6:** The system should display last year's attendance when available (Now thinking about it I will also include a section of the next upcoming).

**REQ-7:** The system should have CRUD operations coded in for the conventions through the API.

**REQ-8:** The system should let users save favorite conventions locally (session or user profile, I might scrape this honestly considering I won’t have user logins).

## Nonfunctional Requirements

**REQ-9:** The system should quickly respond to API requests within three seconds under normal local conditions.

**REQ-10:** The system should work well on both mobile and desktop screens. (I am going to focus on Desktop only for now, I never thought explored the idea of mobile functionality)

**REQ-11:** The system should follow basic security measures. (I think I won’t care about this much for now, if I do a live deployment I will revisit this.)

**REQ-12:** The system should log key actions (search, view, estimate) for debugging and traceability.

## Acceptance Criteria

- **REQ-1:** A search returns relevant conventions from sample data and supports partial matches.
- **REQ-2:** Clicking a search result centers the map on the convention marker and opens a details panel.
- **REQ-3:** Distance is calculated using the Haversine formula and matches manual calculations within 5%.
- **REQ-4:** Gas cost uses distance and an average mpg assumption. Flight estimate uses sample API or mock data and shows a rounded price.
- **REQ-5:** At least three nearby hotels are shown with name, nightly rate, and distance.
- **REQ-6:** Attendance displays a number or "N/A" when not available.
- **REQ-7:** API supports GET, POST, PUT, DELETE for conventions and returns appropriate HTTP status codes.
- **REQ-9:** API responses should be under 3 seconds for standard queries when tested locally.

## Glossary

- **API:** Application Programming Interface
- **CRUD:** Create, Read, Update, Delete  
- **FastAPI:** Python framework for building APIs  
- **Haversine formula:** A method to calculate distances between two latitude/longitude points, possibly will keep this system.
