from fastapi import APIRouter, HTTPException
import requests
from pydantic import BaseModel
from app.database import add_sync_countries, get_connection, filters_countries

router = APIRouter(prefix = "/countries")


class Country(BaseModel):
    country: str
    capital: str
    population: int
    region: str 

url = "https://restcountries.com/v3.1/all?fields=name,capital,population,region"

# ==========================
# REFRESH BUTTON
# ==========================
@router.post("/sync") # Refresh Button
def sync_countries():
    response = requests.get(url) # Data from API
    data = response.json() # Converts too Json
        
    conn = get_connection()
    cursor = conn.cursor()
        
    for country in data: # Loop through each data.
        name = country["name"]["common"]
        capital = country["capital"][0] if country["capital"] else None
        population = country["population"]
        region = country["region"]
            
        add_sync_countries(cursor, name, capital, population, region)
        
    conn.commit()
    conn.close()
        
    return{"message": "Synced completed."}
        
@router.get("/")
def filtered_countries(country: str = None,
                        capital: str = None, 
                        population: int = None, 
                        region: str = None ):
    
    return filters_countries(country, capital, population, region)







