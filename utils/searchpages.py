# import all modules needed
import csv

async def get(bus):
    # find operator of bus
    if bus[0] == "D":
        numbertest = bus[1:]
        operator = "Dysons"
    elif bus[0] == "V":
        numbertest = bus[1:]
        operator = "Ventura"
    elif bus[0] == "K":
        numbertest = bus[1:]
        operator = "Kinetic"
    elif bus[0] == "C":
        numbertest = bus[1:]
        operator = "CDC"
    elif bus[0] == "S":
        numbertest = bus[1:]
        operator = "Skybus"
    elif bus[:2] == "TS":
        numbertest = bus[2:]
        operator = "Transit Systems"
    elif bus[:2] == "MK":
        numbertest = bus[2:]
        operator = "McKenzies"
    elif len(bus) == 6: # numberplate was used
        operator = "platenumber"
    else:
        messagetosend = f'''Bus not found'''
        plate = ""
        body = ""
        operator = ""
        bus = ""
        return messagetosend, plate,body,chassis,operator,bus # return error message
    if operator != "platenumber":
        with open('utils/bussets.csv','r') as bussetsFile:
            reader = csv.reader(bussetsFile)
            for row in reader:
                if row[0] == numbertest and row[2] == operator:
                    body = row[4]
                    chassis = row[3]
                    plate = row[1]
                    depot = row[7]
                    livery = row[6]
                    body_date = row[5]
                    myki = row[8]
                    bus = numbertest
    elif operator == "platenumber":
        with open('utils/bussets.csv','r') as bussetsFile:
            reader = csv.reader(bussetsFile)
            for row in reader:
                if row[1] == bus:
                    body = row[4]
                    chassis = row[3]
                    plate = row[1]
                    depot = row[7]
                    bus = row[0]
                    body_date = row[5]
                    livery = row[6]
                    myki = row[8]
                    operator = row[2]
    try:
        # build table to return
        messagetosend = f'''<table style="border: 2px solid black;">
            <tr>
                <td>
                    <b><p>{bus} ({plate})</p></b>
                </td>
            </tr>
            <tr>
                <td>
                    <b><p>Depot</p></b>
                    <p>{depot}</p>
                </td>
                <td>
                    <b><p>Operator</p></b>
                    <p>{operator}</p>
                </td>
            </tr>
            <tr>
                <td colspan="3">
                    <b><p>Body</p></b>
                    <p>{body}</p>
                </td>
            </tr>
            <tr>
                <td colspan="3">
                    <b><p>Chassis</p></b>
                    <p>{chassis}</p>
                </td>
            </tr>
            <tr>
                <td>
                    <b><p>Body Date</p></b>
                    <p>{body_date}</p>
                </td>
            </tr>
            <tr>
                <td>
                    <b><p>Livery</p></b>
                    <p>{livery}</p>
                </td>
            </tr>
            <tr>
                <td>
                    <b><p>Myki Generation</p></b>
                    <p>{myki}</p>
                </td>
            </tr>
        </table>'''
        return messagetosend, plate,body,chassis,operator,bus
    except:
        messagetosend = f'''Bus not found''' # error message
        plate = ""
        body = ""
        operator = ""
        bus = ""
        return messagetosend, plate,body,chassis,operator,bus
    