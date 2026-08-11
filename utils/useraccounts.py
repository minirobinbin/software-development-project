import base64
import csv
import random
from flask import session
import os

async def signin(username, password):
    with open("utils/accounts.csv", 'r') as accountfile:
        reader = csv.reader(accountfile)
        next(reader)

        for line in reader:
            decodeduser = base64.b64decode(line[0]).decode('utf-8')
            decodedpass = base64.b64decode(line[1]).decode('utf-8')

            if decodeduser == username:
                if decodedpass == password:
                    session['userid'] = line[2]
                    return line[2] 
                else:
                    return "Incorrect password"
        return "Incorrect username"

def makeuserid():
    userids = []
    with open("utils/accounts.csv",'r') as file:
        reader = csv.reader(file)
        next(reader)
        for row in reader:
            userids.append(row[2])
    userid = random.sample(range(10000, 99999), 1)[0]
    if userid not in userids:
        return userid
    else:
        return makeuserid()

async def signup(username, password):
    if not os.path.exists("utils/accounts.csv"):
        with open("utils/accounts.csv", "w", newline="") as accountfile:
            writer = csv.writer(accountfile)
            writer.writerow(["username", "password", "userid"])
    with open("utils/accounts.csv", 'r') as accountfile:
        reader = csv.reader(accountfile)
        next(reader)
        for line in reader:
            decodeduser = base64.b64decode(line[0]).decode('utf-8')
            if decodeduser == username:
                return "username already taken"
    
    with open("utils/accounts.csv", 'a') as accountfile:
        userid = makeuserid()
        save = f"{base64.b64encode(username.encode('utf-8')).decode('utf-8')},{base64.b64encode(password.encode('utf-8')).decode('utf-8')},{userid}\n"
        accountfile.write(save)
    return f"account signed up: {userid}"


    