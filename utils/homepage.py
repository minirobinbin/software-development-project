import utils.supportfunctions.busdata as busdata
import utils.supportfunctions.location as location

async def get():
    bus = await busdata.get()
    buses = ''
    for service in bus:
        buses += f'''{service} - Running {bus[service][0]}, {bus[service][1]}sec delayed | '''
    buslocation = await location.get()
    return buses, buslocation