import requests
import pandas as pd
from io import StringIO
from typing import Optional, List
from pydantic import BaseModel

class ThermalAnomaly(BaseModel):
    latitude: float
    longitude: float
    brightness: float
    scan: float
    track: float
    acq_date: str
    acq_time: str
    satellite: str
    instrument: str
    confidence: str
    version: str
    bright_t31: float
    frp: float
    daynight: str

class FIRMSClient:
    def __init__(self, api_key: str):
        self.api_key = api_key
        self.base_url = "https://firms.modaps.eosdis.nasa.gov/api/area/csv"

    def get_latest_anomalies(self, area: str, source: str = "VIIRS_SNPP_NRT", day_range: int = 1) -> List[ThermalAnomaly]:
        """
        Fetches thermal anomalies from NASA FIRMS.
        area: 'world' or coords like 'west,south,east,north'
        source: 'MODIS_NRT', 'VIIRS_SNPP_NRT', 'VIIRS_NOAA20_NRT'
        """
        url = f"{self.base_url}/{self.api_key}/{source}/{area}/{day_range}"
        response = requests.get(url)
        if response.status_code != 200:
            print(f"Error fetching data: {response.text}")
            return []
        
        df = pd.read_csv(StringIO(response.text))
        anomalies = []
        for _, row in df.iterrows():
            anomalies.append(ThermalAnomaly(**row.to_dict()))
        return anomalies

# Example usage (simulated)
if __name__ == "__main__":
    # This requires an API key. For simulation, we return empty list if key is missing.
    client = FIRMSClient(api_key="SIMULATED_KEY")
    # anomalies = client.get_latest_anomalies("world")
    # print(anomalies)
