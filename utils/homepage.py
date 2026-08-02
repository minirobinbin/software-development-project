import utils.supportfunctions.busdata as busdata
import utils.supportfunctions.location as location

async def get():
    bus = await busdata.get()
    buses = f'''<table id='bus'>'''
    for service in bus:
        buses += f'''<tr>    <td>
                <p>{service} - Running {bus[service][0]}, {bus[service][1]}sec delayed</p>
            </td></tr>'''
    buses += '''</table>'''
    buslocation = await location.get()
    return buses, buslocation