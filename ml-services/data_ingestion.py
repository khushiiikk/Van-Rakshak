import requests
import numpy as np
import time

def fetch_thermal_data(region_bounds):
    """
    Mock function to fetch thermal data for a specific region.
    In a real scenario, this might call NASA FIRMS API or Google Earth Engine.
    """
    # Simulate API call latency
    time.sleep(1)
    
    # Return synthetic thermal data: (lat, lon, temperature)
    # region_bounds format: (min_lat, min_lon, max_lat, max_lon)
    num_samples = 50
    lat = np.random.uniform(region_bounds[0], region_bounds[2], num_samples)
    lon = np.random.uniform(region_bounds[1], region_bounds[3], num_samples)
    temp = np.random.normal(30, 5, num_samples) # Normal range
    
    # Randomly inject an anomaly
    if np.random.random() > 0.8:
        temp[0] = 85.0 # Fire!
        
    return list(zip(lat, lon, temp))

if __name__ == "__main__":
    bounds = (18.5, 73.5, 19.5, 74.5)
    data = fetch_thermal_data(bounds)
    print(f"Fetched {len(data)} thermal data points.")
    for d in data[:5]:
        print(d)
