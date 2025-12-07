from fastapi import FastAPI, Query
from typing import Optional
import time
from geopy.distance import geodesic

from alg.mergesort import mergesort
from app.database import init_db, get_all_conventions, search_conventions, get_convention_by_id, log_action

app = FastAPI(
    title="Con-Map-Track API",
    description="Furry convention finder with distance calculation",
    version="0.7.0"
)


@app.on_event("startup")
async def startup_event():
    print("Starting up...")
    init_db()


@app.get("/")
def read_root():
    return {"message": "Hello WORLD!", "version": "0.7.0"}


@app.get("/health")
def health_check():
    return {"status": "ok"}


def calculate_distance_miles(lat1, lon1, lat2, lon2):
    point1 = (lat1, lon1)
    point2 = (lat2, lon2)
    return geodesic(point1, point2).miles


def sort_conventions_by_distance(conventions):
    return mergesort(conventions, key=lambda x: x.get('distance', float('inf')))


@app.get("/api/conventions")
async def api_search_conventions(
    q: Optional[str] = Query(None, description="Search query"),
    lat: Optional[float] = Query(None, description="User latitude"),
    lng: Optional[float] = Query(None, description="User longitude"),
    radius: Optional[int] = Query(5000, description="Radius in miles")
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
    
    log_action("view_detail", f"convention_id={convention_id}, name={con['name']}")
    
    return {
        "convention": con,
        "status": "ok"
    }


if __name__ == "__main__":
    import uvicorn
    print("Starting server...")
    uvicorn.run(app, host="127.0.0.1", port=8000, reload=True)