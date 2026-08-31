# import all modules needed
import utils.supportfunctions.busdata as busdata
import utils.supportfunctions.platetolocation as platetolocation

async def get():
    bus = await busdata.get() # get data for moving text of home screen
    buses = ''
    for service in bus:
        buses += f'''{service} - Running {bus[service][0]}, {bus[service][1]}sec delayed | '''
    buslocation = await platetolocation.get() # get all bus locations from ptv
    return buses, buslocation