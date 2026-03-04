from app.main import app
from fastapi.testclient import TestClient # Tests for endpoints

client = TestClient(app)

def test_all_countries():
    response = client.get("/countries")
    assert response.status_code == 200

def test_filter_by_country():
    response = client.get("/countries?country=india")
    
    assert response.status_code == 200
    
    data = response.json()
    
    assert isinstance(data, list)
    assert len(data) > 0
    assert data[0]["country"].lower() == "india"

def test_filter_by_region():
    response = client.get("/countries?region=asia")
    assert response.status_code == 200