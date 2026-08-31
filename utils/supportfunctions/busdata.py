# import all modules needed
import requests
import json
from dotenv import *

config = dotenv_values(".env")
OTHER_API_URL = config['OTHER_API_URL'] # get special api to get data
async def get():
    url = OTHER_API_URL
    headers = {"User-Agent": "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/148.0.0.0 Safari/537.36 Edg/148.0.0.0"} # pretend to be a broswer
    response = requests.get(url, headers=headers).content
    data = json.loads(response) # decrypt the json file into a dictionary

    buses = {
        'BS14RO': '1390',
        'BS11RC': '1361',
        'BS11RB': '1360',
        'BS14FW': '1386',
        'BS15AZ': '1394'
    }

    services = {}
    for bus in data:
        if bus in buses:
            # print(f"{bus} is running {data[bus]['route_id']}, delayed by {data[bus]['delay']}")
            services[bus] = [data[bus]['route_id'],data[bus]['delay']]
    return services