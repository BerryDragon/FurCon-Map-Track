import pytest
from fastapi.testclient import TestClient
from app.main import app, calculate_distance_miles
from app.database import init_db, get_all_conventions
import os

client = TestClient(app)


@pytest.fixture(scope="module", autouse=True)
def setup_test_database():
    print("\nSetting up test database...")
    init_db()
    yield
    print("\nTests COMPLETED")


def test_root_endpoint():
    response = client.get("/")
    assert response.status_code == 200
    data = response.json()
    assert "message" in data


def test_health_check():
    response = client.get("/health")
    assert response.status_code == 200
    data = response.json()
    assert data["status"] == "ok"


def test_search_all_conventions():
    response = client.get("/api/conventions")
    assert response.status_code == 200
    
    data = response.json()
    assert "conventions" in data
    assert "count" in data
    assert data["count"] > 0
    print(f"\nFound {data['count']} conventions")


def test_search_by_name():
    response = client.get("/api/conventions?q=Anthrocon")
    assert response.status_code == 200
    
    data = response.json()
    assert data["count"] > 0
    
    found = False
    for con in data["conventions"]:
        if "Anthrocon" in con["name"]:
            found = True
            break
    assert found, "Should find Anthrocon"


def test_search_by_city():
    response = client.get("/api/conventions?q=Pittsburgh")
    assert response.status_code == 200
    
    data = response.json()
    assert data["count"] > 0
    
    found = False
    for con in data["conventions"]:
        if "Pittsburgh" in con["city"]:
            found = True
            break
    assert found


def test_search_by_state():
    response = client.get("/api/conventions?q=CA")
    assert response.status_code == 200
    
    data = response.json()
    assert data["count"] > 0


def test_search_no_results():
    response = client.get("/api/conventions?q=ZZZZNONEXISTENT999")
    assert response.status_code == 200
    
    data = response.json()
    assert data["count"] == 0


def test_distance_calculation_accuracy():
    pitt_lat, pitt_lng = 40.4406, -79.9959
    philly_lat, philly_lng = 39.9526, -75.1652
    
    distance = calculate_distance_miles(pitt_lat, pitt_lng, philly_lat, philly_lng)
    
    expected = 258
    margin = expected * 0.05
    assert abs(distance - expected) <= margin


def test_distance_same_location():
    distance = calculate_distance_miles(40.4406, -79.9959, 40.4406, -79.9959)


def test_search_with_location():
    response = client.get("/api/conventions?lat=40.4406&lng=-79.9959&radius=100")
    assert response.status_code == 200
    
    data = response.json()
    assert data["count"] > 0
    
    for con in data["conventions"]:
        assert "distance" in con
        assert con["distance"] is not None
        assert con["distance"] <= 100
    
    first_con = data["conventions"][0]
    assert "Anthrocon" in first_con["name"]
    assert first_con["distance"] < 10


def test_distance_sorting():
    response = client.get("/api/conventions?lat=27.9659&lng=-82.8001&radius=1000")
    assert response.status_code == 200
    
    data = response.json()
    
    if data["count"] >= 2:
        distances = []
        for con in data["conventions"]:
            distances.append(con["distance"])
        
        sorted_distances = sorted(distances)
        assert distances == sorted_distances


def test_radius_filtering():
    response = client.get("/api/conventions?lat=32.7767&lng=-96.7970&radius=50")
    assert response.status_code == 200
    
    data = response.json()
    
    for con in data["conventions"]:
        assert con["distance"] <= 50


def test_response_time_under_3_seconds():
    response = client.get("/api/conventions?lat=40.4406&lng=-79.9959")
    assert response.status_code == 200
    
    data = response.json()
    assert data["response_time_ms"] < 3000
    print(f"\nResponse time: {data['response_time_ms']:.2f}ms")


def test_performance_large_radius():
    response = client.get("/api/conventions?lat=39.8283&lng=-98.5795&radius=5000")
    assert response.status_code == 200
    
    data = response.json()
    assert data["response_time_ms"] < 3000


def test_get_convention_by_id():
    response = client.get("/api/conventions/1")
    assert response.status_code == 200
    
    data = response.json()
    assert "convention" in data
    assert data["convention"]["name"] == "Anthrocon"


def test_get_nonexistent_convention():
    response = client.get("/api/conventions/99999")
    assert response.status_code == 200
    
    data = response.json()
    assert data["status"] == "error"


def test_edge_case_zero_coordinates():
    response = client.get("/api/conventions?lat=0&lng=0&radius=10000")
    assert response.status_code == 200
    
    data = response.json()
    assert "conventions" in data
    assert data["status"] == "ok"
    
    for con in data["conventions"]:
        assert "distance" in con
        assert con["distance"] is not None


def test_edge_case_extreme_north():
    response = client.get("/api/conventions?lat=71.2906&lng=-156.7886&radius=5000")
    assert response.status_code == 200
    
    data = response.json()
    assert data["count"] >= 0
    
    for con in data["conventions"]:
        assert con["distance"] is not None
        assert con["distance"] > 1000


def test_edge_case_negative_coordinates():
    response = client.get("/api/conventions?lat=-33.8688&lng=151.2093&radius=20000")
    assert response.status_code == 200
    
    data = response.json()
    assert data["status"] == "ok"


def test_edge_case_zero_radius():
    response = client.get("/api/conventions?lat=40.4406&lng=-79.9959&radius=0")
    assert response.status_code == 200
    
    data = response.json()
    assert data["count"] == 0


def test_logging_creates_file():
    client.get("/api/conventions?q=test")
    assert os.path.exists("logs/actions.log")


def test_logging_contains_entries():
    client.get("/api/conventions?q=Anthrocon")
    
    with open("logs/actions.log", "r") as f:
        content = f.read()
    
    assert "search" in content