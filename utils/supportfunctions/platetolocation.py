# import all modules needed
import requests
from google.transit import gtfs_realtime_pb2
from datetime import datetime
from dotenv import *

config = dotenv_values(".env")
TRANSPORT_VIC_API_KEY = config['TRANSPORT_VIC_API_KEY'] # get api key from .env file
async def get(bus=None):
    # print(bus)
    url = "https://api.opendata.transport.vic.gov.au/opendata/public-transport/gtfs/realtime/v1/bus/vehicle-positions"
    headers = {"KeyId": TRANSPORT_VIC_API_KEY}
    response = requests.get(url, headers=headers)

    if response.status_code != 200:
        return {}

    feed = gtfs_realtime_pb2.FeedMessage()
    feed.ParseFromString(response.content)

    buslocation = {}

    now = datetime.now().strftime("%H:%M")

    for entity in feed.entity:
        if not entity.HasField("vehicle"):
            continue

        vehicle = entity.vehicle
        number_plate = vehicle.vehicle.id
        route_id = vehicle.trip.route_id
        start_time = vehicle.trip.start_time
        location = f"{vehicle.position.latitude},{vehicle.position.longitude}"
        bearing = vehicle.position.bearing
        trip_id = vehicle.trip.trip_id

        # Only include buses that have already started
        if datetime.strptime(start_time, "%H:%M:%S").strftime("%H:%M") > now:
            continue

        # return only one bus
        if bus:
            if number_plate == bus:
                buslocation[trip_id] = {
                    "number_plate": number_plate,
                    "text": f'<a href="https://transportvic.me/bus/tracker/fleet?fleet={number_plate}">{route_id}</a>',
                    "location": location,
                    "bearing": bearing,
                    "colour": 'FE5000'
                }
                # print("single bus", buslocation)
                return buslocation

        # return all buses
        else:
            buslocation[trip_id] = {
                "number_plate": number_plate,
                "text": f'<a href="https://transportvic.me/bus/tracker/fleet?fleet={number_plate}">{route_id}</a>',
                "location": location,
                "bearing": bearing,
                "colour": 'FE5000'
            }
    # print("all buses", buslocation)
    return buslocation
