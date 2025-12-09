import json
from datetime import datetime
import requests
from pathlib import Path
from dotenv import load_dotenv
import os

Data_dir=Path(__file__).resolve().parents[1]/"data"/"raw"
Data_dir.mkdir(parents=True,exist_ok=True)

load_dotenv()
key=os.getenv("nasa_api_key")
def extract_nasa_data():
    url="https://api.nasa.gov/planetary/apod"
    param={
        "api_key":key,

    }
    resp=requests.get(url,params=param)
    resp.raise_for_status()
    data=resp.json()

    filename=Data_dir/f"Nasa_{datetime.now().strftime("%Y%m%d_%H%M%S")}.json"
    filename.write_text(json.dumps(data,indent=2))

    print(f"Extracted nasa data and saved to :{filename}")

    return data

if __name__=="__main__":
    extract_nasa_data()
    