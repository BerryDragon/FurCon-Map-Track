# Traceability Table

| REQ ID | Requirement | Class Diagram Element | Sequence Diagram | ERD Table / Column | Planned Test |
|--------|-------------|----------------------|------------------|-------------------|--------------|
| REQ-1 | Search conventions by name, city, or date | SearchService, UIController | Search Sequence | conventions.name, conventions.city, conventions.start_date | TC-01_search_returns_results |
| REQ-2 | Display convention on interactive map | MapService, MapMarker, UIController | Search Sequence | conventions.latitude, conventions.longitude | TC-02_map_marker_display |
| REQ-3 | Calculate and display distance | SearchService, Convention | Search Sequence, Estimate Sequence | conventions.latitude, conventions.longitude | TC-03_distance_calculation |
| REQ-4 | Estimate travel costs | TravelEstimator (not in current diagram) | Estimate Sequence | travel_estimates.cost, travel_estimates.estimate_type | TC-04_cost_estimation |
| REQ-5 | List nearby hotels | HotelFinder (not in current diagram) | Estimate Sequence | hotels.name, hotels.nightly_rate, hotels.distance_to_venue | TC-05_hotels_listed |
| REQ-6 | Display last year's attendance | Convention | Search Sequence | conventions.last_year_attendance | TC-06_attendance_display |
| REQ-7 | CRUD operations via API | DataRepository, Convention | All Sequences | conventions.* (all columns) | TC-07_api_crud |
| REQ-8 | Save favorite conventions locally | UIController, Convention | Search Sequence | Session storage (not database) | TC-08_save_favorites |
| REQ-9 | API response within 3 seconds | All API components | All Sequences | N/A (performance test) | TC-09_performance |
| REQ-10 | Responsive UI for desktop | UIController, MapService | All Sequences | N/A (UI test) | TC-10_responsive_ui |
| REQ-11 | Basic security practices | All API components | All Sequences | N/A (security audit) | TC-11_security_check |
| REQ-12 | Log key actions | All components | All Sequences | logs table (if implemented) | TC-12_logging_verification |
