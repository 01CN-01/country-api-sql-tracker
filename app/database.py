import sqlite3

# ====================
# Connect to Database
# ====================
def get_connection():
    conn = sqlite3.connect("data/countries.db")
    conn.row_factory = sqlite3.Row # Call from title (row["email"]) instead of row[0]
    return conn

# ====================
# Create Table
# ====================
def create_table():
    conn = get_connection()
    cursor = conn.cursor()
    
    cursor.execute(
        """
        CREATE TABLE IF NOT EXISTS countries(
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            country TEXT,
            capital TEXT,
            population INTEGER NOT NULL,
            region TEXT    
        )
        """)
    conn.commit()
    conn.close()
    
# ====================
# Sync data
# ====================
def add_sync_countries(cursor, country, capital, population, region):
    conn = get_connection()
    cursor = conn.cursor()
     
    cursor.execute(
        """
        INSERT INTO countries
            (country, capital, population, region)
        VALUES
            (?, ?, ?, ?)
        """,(
            country,
            capital,
            population,
            region)
    )
    conn.commit()
    conn.close()

def filters_countries(country:str = None,
                      capital: str = None,
                      population: int = None,
                      region: str = None):
    conn = get_connection()
    cursor = conn.cursor()
    
    query = "SELECT * FROM countries WHERE 1=1"
    params = []
    
    if country:
        query += " AND country = ? COLLATE NOCASE" # COLLATE NOCASE, compares it to text (e.g India, india, INDIA)
        params.append(country)
    
    if region:
        query += " AND region = ? COLLATE NOCASE"
        params.append(region)
    
    if capital:
        query += " AND capital = ? COLLATE NOCASE"
        params.append(capital)
    
    if population is not None:
        query += " AND population >= ? COLLATE NOCASE" 
        params.append(population)
    
    cursor.execute(query, params)
    rows = cursor.fetchall()
    
    conn.close() 
    return rows


   
    