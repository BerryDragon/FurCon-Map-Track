from fastapi import FastAPI, Query
from fastapi.responses import FileResponse
from fastapi.staticfiles import StaticFiles
from typing import Optional
import time
from geopy.distance import geodesic
import sqlite3

from alg.mergesort import mergesort
from app.database import init_db, get_all_conventions, search_conventions, get_convention_by_id, log_action

app = FastAPI(
    title="Con-Map-Track API thing",
    description="Furry convention finder with distance calculations",
    version="0.8"
)

app.mount("/static", StaticFiles(directory="app/static"), name="static")

init_db()


@app.get("/")
def read_root():
    return FileResponse("app/templates/index.html")


@app.get("/health")
def health_check():
    return {"status": "ok"}


def calculate_distance_miles(lat1, lon1, lat2, lon2):
    point1 = (lat1, lon1)
    point2 = (lat2, lon2)
    return geodesic(point1, point2).miles


def estimate_travel_cost(distance_miles):
    gas_cost = distance_miles * 0.50
    
    if distance_miles < 300:
        flight_cost = 0
    elif distance_miles < 1000:
        flight_cost = 200
    elif distance_miles < 2000:
        flight_cost = 350
    else:
        flight_cost = 500
    
    return {
        "distance_miles": round(distance_miles, 1),
        "gas_cost": round(gas_cost, 2),
        "flight_estimate": flight_cost,
        "note": "Estimates based on average costs"
    }


def sort_conventions_by_distance(conventions):
    return mergesort(conventions, key=lambda x: x.get('distance', float('inf')))


@app.get("/api/conventions")
async def api_search_conventions(
    q: Optional[str] = Query(None, description="Search query"),
    lat: Optional[float] = Query(None, description="User latitude"),
    lng: Optional[float] = Query(None, description="User longitude"),
    radius: Optional[int] = Query(5000, description="Radius in miles"),
    limit: int = Query(100, description="Maximum results")
):
    start_time = time.time()
    
    if q:
        conventions = search_conventions(q)
    else:
        conventions = get_all_conventions()
    
    if lat is not None and lng is not None:
        for con in conventions:
            try:
                distance = calculate_distance_miles(lat, lng, con['latitude'], con['longitude'])
                con['distance'] = distance
            except:
                con['distance'] = None
        
        conventions_with_distance = []
        for con in conventions:
            if con.get('distance') is not None and con['distance'] <= radius:
                conventions_with_distance.append(con)
        conventions = conventions_with_distance
        
        conventions = sort_conventions_by_distance(conventions)
    else:
        conventions.sort(key=lambda x: x.get('popularity_rank', 999))
    
    conventions = conventions[:limit]
    
    end_time = time.time()
    response_time = (end_time - start_time) * 1000
    
    log_details = f"query={q}, lat={lat}, lng={lng}, results={len(conventions)}"
    log_action("search", log_details)
    
    return {
        "conventions": conventions,
        "count": len(conventions),
        "response_time_ms": round(response_time, 2),
        "status": "ok"
    }


@app.get("/api/conventions/{convention_id}")
async def api_get_convention_detail(convention_id: int):
    con = get_convention_by_id(convention_id)
    
    if not con:
        return {"status": "error", "error": "Convention not found"}
    
    travel_cost = None
    if con.get('distance'):
        travel_cost = estimate_travel_cost(con['distance'])
    
    log_action("view_detail", f"convention_id={convention_id}, name={con['name']}")
    
    return {
        "convention": con,
        "travel_estimate": travel_cost,
        "status": "ok"
    }
    
    
@app.post("/api/conventions")
async def create_convention(
    name: str = Query(...),
    city: str = Query(...),
    state: str = Query(...),
    start_date: str = Query(...),
    end_date: str = Query(...),
    latitude: float = Query(...),
    longitude: float = Query(...),
    website_url: str = Query(None),
    last_year_attendance: int = Query(None)
):
    conn = sqlite3.connect('data/conventions.db')
    cursor = conn.cursor()
    
    cursor.execute("""
        INSERT INTO conventions 
        (name, city, state, start_date, end_date, latitude, longitude, website_url, last_year_attendance)
        VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?)
    """, (name, city, state, start_date, end_date, latitude, longitude, website_url, last_year_attendance))
    
    conn.commit()
    new_id = cursor.lastrowid
    conn.close()
    
    log_action("create", f"Added convention: {name}")
    
    return {
        "status": "ok",
        "message": "Convention created",
        "convention_id": new_id
    }


@app.put("/api/conventions/{convention_id}")
async def update_convention(
    convention_id: int,
    name: str = Query(None),
    city: str = Query(None),
    state: str = Query(None),
    start_date: str = Query(None),
    end_date: str = Query(None),
    latitude: float = Query(None),
    longitude: float = Query(None),
    website_url: str = Query(None),
    last_year_attendance: int = Query(None)
):
    conn = sqlite3.connect('data/conventions.db')
    cursor = conn.cursor()
    
    updates = []
    values = []
    
    if name: 
        updates.append("name = ?")
        values.append(name)
    if city: 
        updates.append("city = ?")
        values.append(city)
    if state: 
        updates.append("state = ?")
        values.append(state)
    if start_date: 
        updates.append("start_date = ?")
        values.append(start_date)
    if end_date: 
        updates.append("end_date = ?")
        values.append(end_date)
    if latitude is not None: 
        updates.append("latitude = ?")
        values.append(latitude)
    if longitude is not None: 
        updates.append("longitude = ?")
        values.append(longitude)
    if website_url: 
        updates.append("website_url = ?")
        values.append(website_url)
    if last_year_attendance is not None: 
        updates.append("last_year_attendance = ?")
        values.append(last_year_attendance)
    
    if not updates:
        return {"status": "error", "message": "No fields to update"}
    
    values.append(convention_id)
    query = f"UPDATE conventions SET {', '.join(updates)} WHERE convention_id = ?"
    
    cursor.execute(query, values)
    conn.commit()
    conn.close()
    
    log_action("update", f"Updated convention_id={convention_id}")
    
    return {"status": "ok", "message": "Convention updated"}


@app.delete("/api/conventions/{convention_id}")
async def delete_convention(convention_id: int):
    conn = sqlite3.connect('data/conventions.db')
    cursor = conn.cursor()
    
    cursor.execute("DELETE FROM conventions WHERE convention_id = ?", (convention_id,))
    
    if cursor.rowcount == 0:
        conn.close()
        return {"status": "error", "message": "Convention not found"}
    
    conn.commit()
    conn.close()
    
    log_action("delete", f"Deleted convention_id={convention_id}")
    
    return {"status": "ok", "message": "Convention deleted"}

if __name__ == "__main__":
    import uvicorn
    print("Starting server...")
    uvicorn.run(app, host="127.0.0.1", port=8000, reload=True)