

# NASA APOD ETL Pipeline

This project is an **ETL (Extract, Transform, Load) pipeline** that fetches NASA's Astronomy Picture of the Day (APOD) data, processes it, and loads it into a Supabase database.


## Project Overview

The pipeline performs the following steps:

1. **Extract**: Fetches the latest NASA APOD data using NASA’s API.
2. **Transform**: Cleans and formats the JSON data into a CSV file.
3. **Load**: Inserts the cleaned data into a Supabase database table.

This project allows you to automate daily ingestion of NASA APOD data for further analysis or visualization.

---

## Project Structure

```
nasa-apod-etl/
├── data/
│   ├── raw/         # Raw JSON files fetched from NASA API
│   └── staged/      # Cleaned CSV files ready for database ingestion
├── etl/
│   ├── extract.py   # Script to extract data from NASA API
│   ├── transform.py # Script to transform raw JSON data to CSV
│   └── load.py      # Script to load cleaned CSV into Supabase
├── .env             # Environment variables for API keys and Supabase
├── README.md        # Project documentation
└── requirements.txt # Python dependencies
```

---

## Requirements

* Python 3.9+
* [Supabase](https://supabase.com/) account and table setup
* NASA API key

Python packages:

```txt
pandas
requests
python-dotenv
supabase
```

---

## Setup

1. Clone the repository:

```bash
git clone <repo-url>
cd nasa-apod-etl
```

2. Install Python dependencies:

```bash
pip install -r requirements.txt
```

3. Create a `.env` file with the following variables:

```env
nasa_api_key=YOUR_NASA_API_KEY
supabase_url=YOUR_SUPABASE_URL
supabase_key=YOUR_SUPABASE_API_KEY
```

---

## Usage

1. **Extract NASA data:**

```bash
python etl/extract.py
```

2. **Transform raw data:**

```bash
python etl/transform.py
```

3. **Load data into Supabase:**

```bash
python etl/load.py
```

> Each script prints logs to the console, confirming the operation and file paths.

---

## ETL Process

### 1. Extract

* Uses NASA APOD API: `https://api.nasa.gov/planetary/apod`
* Saves the response as a timestamped JSON file in `data/raw/`

### 2. Transform

* Reads the latest JSON file from `data/raw/`
* Converts it to a Pandas DataFrame
* Adds a timestamp column `inserted_at`
* Saves cleaned data as CSV in `data/staged/nasa_cleaned.csv`

### 3. Load

* Reads CSV file from `data/staged/`
* Inserts data into Supabase table `nasa_apod` in batches
* Maps `url` column to `image_url`

---

## Environment Variables

| Variable       | Description                  |
| -------------- | ---------------------------- |
| `nasa_api_key` | API key for NASA APOD API    |
| `supabase_url` | URL of your Supabase project |
| `supabase_key` | Supabase API key             |


