# file not in use anymore

# import all modules needed
import requests
from google.transit import gtfs_realtime_pb2
from datetime import datetime
from dotenv import *

config = dotenv_values(".env")
TRANSPORT_VIC_API_KEY = config['TRANSPORT_VIC_API_KEY'] # get api key from .env file
async def get():
    url = "https://api.opendata.transport.vic.gov.au/opendata/public-transport/gtfs/realtime/v1/bus/vehicle-positions"
    headers = {
        "KeyId": TRANSPORT_VIC_API_KEY
    }
    response = requests.get(url, headers=headers)
    if response.status_code == 200:
            feed = gtfs_realtime_pb2.FeedMessage() # decrypt the gtfs
            feed.ParseFromString(response.content)
            # with open("recentsave.txt", "w") as file:
            #     file.write(str(feed.entity))
            buslocation = {}
            buses = { # special buses
                'BS14RO': '1390',
                'BS11RC': '1361',
                'BS11RB': '1360',
                'BS14FW': '1386',
                'BS15AZ': '1394',
                '8026AO': '703',
                '5457AO': '301',
                '4600AO': '762'
            }
            for entity in feed.entity:
                if entity.HasField("vehicle"):
                    vehicle = entity.vehicle
                    number_plate = vehicle.vehicle.id
                    # if number_plate in buses:
                    route_id = vehicle.trip.route_id
                    start_time = vehicle.trip.start_time
                    location = f"{vehicle.position.latitude},{vehicle.position.longitude}"
                    bearing = vehicle.position.bearing
                    trip_id = vehicle.trip.trip_id
                    if datetime.strptime(start_time, "%H:%M:%S").strftime("%H:%M") < datetime.now().strftime("%H:%M"):
                        colour = 'FE5000'
                        buslocation[trip_id] = {"number_plate":number_plate,"text":f'<a href="searched?busnumber={number_plate}">{route_id}</a>','location':location,"bearing":bearing,'colour':colour} # put all buses with its data into a dictionary
    return buslocation