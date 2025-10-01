import os
import requests
os.environ['OAUTHLIB_INSECURE_TRANSPORT'] = '1'
from flask import Flask, redirect, url_for, session
from flask_dance.contrib.nylas import make_nylas_blueprint, nylas
import mysql.connector
import json



app = Flask(__name__)
app.secret_key = "supersekrit"
nylas_bp = make_nylas_blueprint(
   "ehfcwkv8ct2ko3qnzsdfr8zni",
    "4zsokpy3o4nie4avw62gu0bjh",
)
app.register_blueprint(nylas_bp, url_prefix="/login")

@app.route("/")
def index():

    if not nylas.authorized:
        return redirect(url_for("nylas.login"))
    resp = nylas.get("/account")
    assert resp.ok
    print(nylas.access_token)
    result = resp.json()
    print(result["email_address"])
    print(result["name"])

    
    mydb = mysql.connector.connect(
            host = "capstonedatabse.cj4ekqu8s9ha.us-east-2.rds.amazonaws.com",
            user = "admin",
            password = "Apple123",
            database = "CSE596"
            )

    mycursor = mydb.cursor()

    sql1 = "SELECT Email FROM NylasAccounts WHERE Email = %s"
    val1 = (result["email_address"],)
    mycursor.execute(sql1, val1)
    myresult = [i[0] for i in mycursor.fetchall()]
    rr = len(myresult)

    if rr == 0:
        sql = "INSERT INTO NylasAccounts (Email, Token, UserName) VALUES (%s, %s, %s)"
        val = (result["email_address"], nylas.access_token,result["name"])
        mycursor.execute(sql, val)
        mydb.commit()

    else:
        sql2 = "UPDATE NylasAccounts SET Token = %s WHERE Email = %s"
        val2 = (nylas.access_token, result["email_address"])
        mycursor.execute(sql2, val2)
        sql = "UPDATE NylasAccounts SET AuthorizedStatus = 'TRUE' WHERE Email = %s"
        val = (result["email_address"],)
        mycursor.execute(sql,val)
        mydb.commit()
        mydb.commit()
    
    mydb.close()
    
    #print("\n\n" + resp.text)
    return redirect(url_for("clearsession"))

@app.route("/clearsession")
def clearsession():
    session.clear()
    return redirect(url_for("nylas.login"))

if __name__ == "__main__":
    app.run()
