import requests
import zipfile
from io import BytesIO

url = "https://opendata.transport.vic.gov.au/dataset/3f4e292e-7f8a-4ffe-831f-1953be0fe448/resource/fb152201-859f-4882-9206-b768060b50ad/download/gtfs.zip"

print("downloading zip from ptv")
resp = requests.get(url)
outer_zip = zipfile.ZipFile(BytesIO(resp.content))
print("downloaded")

print("opening zip")
target_inner_zip = None
for name in outer_zip.namelist():
    if name.startswith("4/") and name.endswith("google_transit.zip"):
        target_inner_zip = name
        break

# Read that specific inner zip into memory
inner_zip_bytes = outer_zip.read(target_inner_zip)
inner_zip = zipfile.ZipFile(BytesIO(inner_zip_bytes))

print("getting specific file")
stop_times_data = inner_zip.read("stops.txt")

print("saving file")
with open("stops.txt", "wb") as f:
    f.write(stop_times_data)
