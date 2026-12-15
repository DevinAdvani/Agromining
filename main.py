
import requests

url = "https://maps.isric.org/mapserv"

params = {
    "map": "/map/phh2o.map",
    "SERVICE": "WCS",
    "VERSION": "2.0.1",
    "REQUEST": "GetCoverage",
    "COVERAGEID": "phh2o_0-5cm_mean",
    "FORMAT": "image/tiff",
    "SUBSET": "long(-10,5)",
    "SUBSET2": "lat(45,55)",
    "SUBSETTINGCRS": "http://www.opengis.net/def/crs/EPSG/0/4326",
    "OUTPUTCRS": "http://www.opengis.net/def/crs/EPSG/0/4326"
}

response = requests.get(url, params=params, timeout=180)

response.raise_for_status()

with open("soil_ph.tif", "wb") as f:
    f.write(response.content)

print("Downloaded:", len(response.content), "bytes")
