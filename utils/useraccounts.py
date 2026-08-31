# import all modules needed
import base64
import csv
import random
from flask import session
import os

async def signin(username, password): # login function
    with open("utils/accounts.csv", 'r') as accountfile: # open accounts file
        reader = csv.reader(accountfile)
        next(reader)

        for line in reader:
            decodeduser = base64.b64decode(line[0]).decode('utf-8') # decode usernames
            decodedpass = base64.b64decode(line[1]).decode('utf-8') # devode passwords

            if decodeduser == username:
                if decodedpass == password:
                    session['userid'] = line[2] # save the userid as a cookie
                    return line[2] 
                else:
                    return "Incorrect password"
        return "Incorrect username"

def makeuserid(): # signup process: getting a randomly generated userid
    userids = []
    with open("utils/accounts.csv",'r') as file:
        reader = csv.reader(file)
        next(reader)
        for row in reader:
            userids.append(row[2])
    userid = random.sample(range(10000, 99999), 1)[0]
    if userid not in userids: # checks if userid hasnt been used yet
        return userid
    else:
        return makeuserid()

async def signup(username, password): # signup process
    if not os.path.exists("utils/accounts.csv"): # creates accounts file if it doesnt exsit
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
        save = f"{base64.b64encode(username.encode('utf-8')).decode('utf-8')},{base64.b64encode(password.encode('utf-8')).decode('utf-8')},{userid}\n" # save the user account details
        accountfile.write(save)
    return f"account signed up: {userid}"


    