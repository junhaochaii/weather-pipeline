# Weather Pipeline Project Documentation

## Project Overview

The Weather Pipeline is an ETL (Extract, Transform, Load) application that fetches weather forecast data from the Open-Meteo API, transforms it into a structured format, and stores it in a PostgreSQL database.

---

## Project Structure

```
weather-pipeline/
├── app/
│   ├── extract.py              # Fetches weather data from API
│   ├── transform.py            # Transforms raw data into structured format
│   ├── load.py                 # Loads data into PostgreSQL database
│   ├── pipeline.py             # Main orchestration script
│   ├── test_transform.py       # Test script for transform function
│   └── __pycache__/            # Python cache directory
├── sql/
│   └── init.sql                # Database initialization script
├── logs/                       # Application logs directory
├── docker-compose.yml          # Docker Compose configuration
├── requirements.txt            # Python dependencies
└── venv/                       # Python virtual environment
```

---

## File Descriptions

### `app/extract.py`

**Purpose:** Fetches weather data from the Open-Meteo API

**Functions:**
- `fetch_weather(lat, lon)` - Fetches 24-hour weather forecast for a given latitude/longitude

**Dependencies:** `requests`

**API Details:**
- Base URL: `https://api.open-meteo.com/v1/forecast`
- Returns JSON with hourly data including:
  - Temperature (°C)
  - Precipitation (mm)
  - Showers (mm)

**Output Example:**
```json
{
  "latitude": 40.71,
  "longitude": -74.01,
  "timezone": "America/New_York",
  "hourly": {
    "time": ["2026-05-21T00:00", "2026-05-21T01:00", ...],
    "temperature_2m": [18.5, 17.8, ...],
    "precipitation": [0.0, 0.0, ...],
    "showers": [0.0, 0.0, ...]
  }
}
```

---

### `app/transform.py`

**Purpose:** Transforms raw API response into a structured pandas DataFrame

**Functions:**
- `transform_weather_data(data, city=None)` - Converts nested JSON into a tabular format

**Dependencies:** `pandas`

**Parameters:**
- `data` (dict): Raw weather data from the API
- `city` (str, optional): City name to add as a column

**Output Example:**
```
            timestamp  temperature  precipitation  showers  city
0  2026-05-21T00:00          18.5             0.0      0.0  Singapore
1  2026-05-21T01:00          17.8             0.0      0.0  Singapore
2  2026-05-21T02:00          17.2             0.2      0.1  Singapore
...
23 2026-05-21T23:00          19.4             0.0      0.0  Singapore

[24 rows × 5 columns]
```

---

### `app/load.py`

**Purpose:** Loads transformed weather data into PostgreSQL database

**Functions:**
- `load_to_postgres(df)` - Writes DataFrame to the `weather_snapshots` table

**Dependencies:** `sqlalchemy`, `psycopg2`, `pandas`

**Database Connection:**
- URL: `postgresql://admin:password@localhost:5432/weather_db`
- Table: `weather_snapshots`
- Mode: `append` (adds new records without overwriting)

---

### `app/pipeline.py`

**Purpose:** Main orchestration script that runs the complete ETL pipeline

**Workflow:**
1. Fetches weather data for Singapore (latitude: 1.3521, longitude: 103.8198)
2. Transforms the raw data into a structured DataFrame
3. Loads the DataFrame into the PostgreSQL database
4. Prints success message

**Usage:**
```bash
python app/pipeline.py
```

---

### `app/test_transform.py`

**Purpose:** Test script to validate the transform function with multiple cities

**Cities Tested:**
- Singapore (1.2897, 103.8501)
- Tokyo (35.6762, 139.6503)
- London (51.5072, -0.1276)

**Functionality:**
- Fetches weather data for each city
- Transforms the data and adds city name
- Prints first 5 rows of each DataFrame

**Usage:**
```bash
python app/test_transform.py
```

---

### `sql/init.sql`

**Purpose:** Initializes the PostgreSQL database schema

**Table:** `weather_snapshots`

**Columns:**
| Column | Type | Description |
|--------|------|-------------|
| id | SERIAL PRIMARY KEY | Auto-incrementing unique identifier |
| timestamp | TIMESTAMP | Hour of forecast |
| temperature | FLOAT | Temperature in Celsius |
| precipitation | FLOAT | Precipitation amount in mm |
| showers | FLOAT | Shower amount in mm |
| city | TEXT | City name |

---

### `docker-compose.yml`

**Purpose:** Defines and runs the PostgreSQL database container

**Service:** PostgreSQL 15

**Configuration:**
- Container Name: `weather_postgres`
- Username: `admin`
- Password: `password`
- Database: `weather_db`
- Port: `5432`
- Volume: `postgres_data` (persistent storage)
- Init Script: `./sql/init.sql` (runs on container startup)

**Usage:**
```bash
# Start the database
docker-compose up -d

# Stop the database
docker-compose down

# View logs
docker-compose logs -f
```

---

## Setup Instructions

### Prerequisites
- Python 3.7+
- Docker & Docker Compose
- PostgreSQL client (optional, for manual database access)

### Installation Steps

1. **Clone the repository and navigate to the project directory:**
   ```bash
   cd weather-pipeline
   ```

2. **Create and activate virtual environment:**
   ```bash
   python -m venv venv
   venv\Scripts\activate  # Windows
   source venv/bin/activate  # macOS/Linux
   ```

3. **Install dependencies:**
   ```bash
   pip install -r requirements.txt
   ```

4. **Start PostgreSQL database:**
   ```bash
   docker-compose up -d
   ```

5. **Run the pipeline:**
   ```bash
   python app/pipeline.py
   ```

---

## Workflow Overview

```
Open-Meteo API
     ↓
extract.py (fetch_weather)
     ↓
Raw JSON Data
     ↓
transform.py (transform_weather_data)
     ↓
Pandas DataFrame
     ↓
load.py (load_to_postgres)
     ↓
PostgreSQL Database
```

---

## Dependencies

The project uses the following Python packages (from requirements.txt):

- **requests**: HTTP library for API calls
- **pandas**: Data manipulation and analysis
- **sqlalchemy**: SQL toolkit and ORM
- **psycopg2**: PostgreSQL adapter for Python
- **certifi**: SSL certificates for secure connections

---

## Database Access

### Connect to the database via psql:
```bash
docker exec -it weather_postgres psql -U admin -d weather_db
```

### Common SQL queries:

**View all weather records:**
```sql
SELECT * FROM weather_snapshots;
```

**View records for a specific city:**
```sql
SELECT * FROM weather_snapshots WHERE city = 'Singapore';
```

**Get latest data by city:**
```sql
SELECT city, MAX(timestamp) as latest_update, COUNT(*) as records 
FROM weather_snapshots 
GROUP BY city;
```

---

## Troubleshooting

### PostgreSQL Connection Error
**Error:** `connection to server at "localhost" (::1), port 5432 failed`

**Solution:** Ensure Docker Compose is running:
```bash
docker-compose up -d
docker-compose ps  # Verify the container is running
```

### Module Not Found Error
**Error:** `ModuleNotFoundError: No module named 'requests'`

**Solution:** Ensure virtual environment is activated and dependencies are installed:
```bash
venv\Scripts\activate  # Windows
pip install -r requirements.txt
```

### Permission Error with Virtual Environment
**Error:** `cannot be loaded because running scripts is disabled`

**Solution:** Enable script execution for current process (Windows PowerShell):
```powershell
Set-ExecutionPolicy -Scope Process -ExecutionPolicy RemoteSigned
venv\Scripts\Activate.ps1
```

---

## Future Enhancements

- Add error handling and logging for production use
- Implement scheduling (e.g., cron jobs or Apache Airflow)
- Add data validation and quality checks
- Support for multiple locations/cities dynamically
- Implement data retention policies
- Add API rate limiting to prevent overloading
- Create visualization dashboards using tools like Grafana or Streamlit

---

## Contributing

To add new features or modifications:

1. Update the relevant script (extract.py, transform.py, or load.py)
2. Test changes with `test_transform.py`
3. Run the full pipeline to verify integration
4. Update this documentation

---

## License

This project is open source and available for use.

---

## Contact & Support

For issues or questions about the project, please refer to the code comments in each script.

---

*Last Updated: May 21, 2026*
