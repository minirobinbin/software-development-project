import csv
from flask import url_for
import os
def hextodec(hexnum):
        decnum = int(str(hexnum), 16) 
        return decnum

def dectohex(decnum):
    hexnum = hex(decnum)
    return hexnum[2:].upper()

async def get(bus,date,route,start,end,userid):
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
    elif len(bus) == 6:
        operator = "platenumber"
    if operator != "platenumber":
        with open('utils/bussets.csv','r') as bussetsFile:
            reader = csv.reader(bussetsFile)
            for row in reader:
                if row[0] == numbertest and row[2] == operator:
                    type = f'{row[4]} on {row[3]}'
                    plate = row[1]
                    bus = numbertest
    elif operator == "platenumber":
        with open('utils/bussets.csv','r') as bussetsFile:
            reader = csv.reader(bussetsFile)
            for row in reader:
                if row[1] == bus:
                    type = f'{row[4]} on {row[3]}'
                    plate = row[1]
                    bus = row[0]
                    operator = row[2]
    if os.path.exists(f"utils/userlogs/{userid}.txt"):
        with open(f"utils/userlogs/{userid}.txt", 'r+', newline='') as file:
            data = file.readlines()
            if data == []:
                id = 0
            else:
                id = data[-1].split(',')[0][1:]
    else:
        with open(f"utils/userlogs/{userid}.txt", 'w', newline='') as file:
            id = 0

    id = dectohex(hextodec(id)+1)
    with open(f"utils/userlogs/{userid}.txt",'a') as logs:
        logs.write(f"#{id},{bus},{plate},{operator},{date},{route},{start},{end},{type}\n")

    try:
        photo_path = os.path.join("static", "photos", f"{plate}.png")
    except:
        photo_path = ""
    if os.path.exists(photo_path):
        photo = f"photos/{plate}.png"
        messagetosend = f'''<table style="border: 2px solid black;" id="logged">
                <tr>
                    <td>
                        <b><p>Bus logged</p></b>
                    </td>
                    <td></td>
                    <td></td>
                    <td rowspan="4">
                        <img src="{ url_for('static', filename=photo) }" class="logphoto">
                    </td>
                </tr>
                <tr>
                    <td>
                        <b><p>Route</p></b>
                        <p>{route}</p>
                    </td>
                    <td>
                        <b><p>Operator</p></b>
                        <p>{operator}</p>
                    </td>
                    <td>
                        <b><p>Number</p></b>
                        <p>{bus}</p>
                    </td>
                </tr>
                <tr>
                    <td>
                        <b><p>Number Plate</p></b>
                        <p>{plate}</p>
                    </td>
                    <td>
                        <b><p>Type</p></b>
                        <p>{type}</p>
                    </td>
                    <td>
                        <b><p>Date</p></b>
                        <p>{date}</p>
                    </td>
                </tr>
                <tr>
                    <td colspan="3">
                        <b><p>Trip</p></b>
                        <p>{start} to {end}</p>
                    </td>
                </tr>
                <tr>
                    <td>
                        <p style="font-size: small;">Log ID #{id}</p>
                    </td>
                    <td></td>
                    <td></td>
                    <td>
                        <a href="/quiz?plate={plate}" class="backbutton">Answer some quick questions?</a>
                    </td>
                </tr>
            </table>'''

    else:
        messagetosend = f'''<table style="border: 2px solid black;" id="logged">
            <tr>
                <td>
                    <b><p>Bus logged</p></b>
                </td>
            </tr>
            <tr>
                <td>
                    <b><p>Route</p></b>
                    <p>{route}</p>
                </td>
                <td>
                    <b><p>Operator</p></b>
                    <p>{operator}</p>
                </td>
                <td>
                    <b><p>Number</p></b>
                    <p>{bus}</p>
                </td>
            </tr>
            <tr>
                <td>
                    <b><p>Number Plate</p></b>
                    <p>{plate}</p>
                </td>
                <td>
                    <b><p>Type</p></b>
                    <p>{type}</p>
                </td>
                <td>
                    <b><p>Date</p></b>
                    <p>{date}</p>
                </td>
            </tr>
            <tr>
                <td colspan="3">
                    <b><p>Trip</p></b>
                    <p>{start} to {end}</p>
                </td>
            </tr>
            <tr>
                <td>
                    <p style="font-size: small;">Log ID #{id}</p>
                </td>
                <td></td>
                <td colspan="2">
                    <a href="/quiz?plate={plate}" class="backbutton" >Answer some quick questions?</a>
                </td>
            </tr>
        </table>'''
        
    return messagetosend

async def getlogged(userid):
    logs = {}
    with open(f"utils/userlogs/{userid}.txt",'r') as file:
        reader = csv.reader(file)
        for row in reader:
            logs[row[0]] = {
                "busnumber": row[1],
                "plate": row[2],
                "operator": row[3],
                "date": row[4],
                "route": row[5],
                "start": row[6],
                "end": row[7],
                "type": row[8]
            }
    messagetosend = ""
    for log in logs:
        try:
            photo_path = os.path.join("static", "photos", f"{logs[log]['plate']}.png")
        except:
            photo_path = ""
        if os.path.exists(photo_path):
            photo = f"photos/{logs[log]['plate']}.png"
            messagetosend += f'''<table class="log">
                    <tr style: 22px;>
                        <td>
                            <b><p>Log ID {log}</p></b>
                        </td>
                        <td></td>
                        <td></td>
                        <td rowspan="4">
                            <img src="{ url_for('static', filename=photo) }" class="logphoto">
                        </td>
                        <td style="width:1px;">
                            <form action="{ url_for('deletelog') }" method="post">
                                <button type="submit" class="delete-btn" name="log" value="{log}"><i class="fas fa-trash"></i></button>
                            </form>
                        </td>
                    </tr>
                    <tr>
                        <td>
                            <b><p>Route</p></b>
                            <p>{logs[log]['route']}</p>
                        </td>
                        <td>
                            <b><p>Operator</p></b>
                            <p>{logs[log]['operator']}</p>
                        </td>
                        <td>
                            <b><p>Number</p></b>
                            <p>{logs[log]['busnumber']}</p>
                        </td>
                    </tr>
                    <tr>
                        <td>
                            <b><p>Number Plate</p></b>
                            <p>{logs[log]['plate']}</p>
                        </td>
                        <td>
                            <b><p>Type</p></b>
                            <p>{logs[log]['type']}</p>
                        </td>
                        <td>
                            <b><p>Date</p></b>
                            <p>{logs[log]['date']}</p>
                        </td>
                    </tr>
                    <tr>
                        <td colspan="3">
                            <b><p>Trip</p></b>
                            <p>{logs[log]['start']} to {logs[log]['end']}</p>
                        </td>
                    </tr>
                </table>'''
        else:
            messagetosend += f'''<table class="log">
                    <tr style: 22px;>
                        <td>
                            <b><p>Log ID {log}</p></b>
                        </td>
                        <td></td>
                        <td></td>
                        <td rowspan="4">
                            <img src="{ url_for('static', filename="bus.png") }" class="logphoto">
                        </td>
                        <td style="width:1px;">
                            <form action="{ url_for('deletelog') }" method="post">
                                <button type="submit" class="delete-btn" name="log" value="{log}"><i class="fas fa-trash"></i></button>
                            </form>
                        </td>
                    </tr>
                    <tr>
                        <td>
                            <b><p>Route</p></b>
                            <p>{logs[log]['route']}</p>
                        </td>
                        <td>
                            <b><p>Operator</p></b>
                            <p>{logs[log]['operator']}</p>
                        </td>
                        <td>
                            <b><p>Number</p></b>
                            <p>{logs[log]['busnumber']}</p>
                        </td>
                        
                    </tr>
                    <tr>
                        <td>
                            <b><p>Number Plate</p></b>
                            <p>{logs[log]['plate']}</p>
                        </td>
                        <td>
                            <b><p>Type</p></b>
                            <p>{logs[log]['type']}</p>
                        </td>
                        <td>
                            <b><p>Date</p></b>
                            <p>{logs[log]['date']}</p>
                        </td>
                    </tr>
                    <tr>
                        <td colspan="3">
                            <b><p>Trip</p></b>
                            <p>{logs[log]['start']} to {logs[log]['end']}</p>
                        </td>
                        <td></td>
                        <td></td>
                        <td>
                            <form action="{ url_for('deletelog') }" method="post">
                                <button type="submit" class="delete-btn" name="log" value="{log}"><i class="fas fa-trash"></i></button>
                            </form>
                        </td>
                    </tr>
                </table>'''
    return messagetosend