from nylas import APIClient
import mysql.connector
import socket
import requests
import re





#message populate function
def insertIntoMessages(Mid,subject):
   
    try:
        sql = "INSERT into Messages (Id,Subject) Values (%s,%s)"
        val = (Mid,subject)
        mycursor.execute(sql,val)
        mydb.commit()
    except:
        print("error in Insert into message")

    

def insertIntoMessageTo(mid,email):
    
    try:
        sql = "INSERT into Messages_To (MessageId,Email) Values (%s,%s)"
        val = (mid,email)
        mycursor.execute(sql,val)
        mydb.commit()
    except:
        print("error in Insert into message_to")


def insertIntoMessageFrom(mid,email):
    
    try:
        sql = "INSERT into Messages_From (MessageId,Email) Values (%s,%s)"
        val = (mid,email)
        mycursor.execute(sql,val)
        mydb.commit()
    except:
        print("error in Insert into message_from")


def insertIntoMessageCC(mid,email):
    
    try:
        sql = "INSERT into Messages_Cc (MessageId,Email) Values (%s,%s)"
        val = (mid,email)
        mycursor.execute(sql,val)
        mydb.commit()
    except:
        print("error in Insert into message_cc")


def insertIntoMessageBCC(mid,email):
    
    try:
        sql = "INSERT into Messages_Bcc (MessageId,Email) Values (%s,%s)"
        val = (mid,email)
        mycursor.execute(sql,val)
        mydb.commit()
    except:
        print("error in Insert into message_bcc")









mydb = mysql.connector.connect(
        host = "capstonedatabse.cj4ekqu8s9ha.us-east-2.rds.amazonaws.com",
        user = "admin",
        password = "Apple123",
        database = "CSE596"
        )
mycursor = mydb.cursor()

 
#print(mydb)







mycursor.execute("SELECT token FROM NylasAccounts")
tokens = [i[0] for i in mycursor.fetchall()]
print(tokens)
print("\n")

for j in tokens:
    data = []
    count = 0
    try:
        nylas = APIClient(
            'ehfcwkv8ct2ko3qnzsdfr8zni',
            '4zsokpy3o4nie4avw62gu0bjh',
            j
            )
        try:
            sql = "UPDATE NylasAccounts SET AuthorizedStatus = 'TRUE' WHERE Token = %s"
            val = (j,)
            mycursor.execute(sql,val)
            mydb.commit()
        except:
            print("phase 1 failed")

        print("opened",nylas.account.email_address)

        #fetch last messageid
        try:
            sql = "SELECT LastMessageId FROM NylasAccounts WHERE Email = %s"
            val = (nylas.account.email_address,)
            mycursor.execute(sql,val)
            lastmessid = [i[0] for i in mycursor.fetchall()]
        except:
            print("last message id not fected. Exiting...")
            quit()
        
        
        try:
            x = nylas.messages.all()
            print("Loading new messages....")   
            for message in x:
                if lastmessid[0] == message.id:
                    break
                else:
                    data.append([message.id,message.subject,message.from_, message.to, message.cc, message.bcc])
            print("Completed.")
            count = len(data)
            print("Number of new messages found:",count)
        except:
            print("Loading Failed, Exiting...")
            quit()



        
        try:
            
            print("Extracting info from new messages...")
            for p in range(count):
                fromstr = []
                tostr = []
                ccstr = []
                bccstr = []
                
                #Message Id
                if data[p][0]:
                    mid = str(data[p][0])
               
                #Message subject
                if data[p][1]:
                    subject = str(data[p][1])
                    
                #calling insert function
                insertIntoMessages(mid,subject)
                
                
                #Message field 'from'
                if data[p][2]:
                    y = 0
                    for t in data[p][2]:
                        str1 = str(data[p][2][y])
                        y = y+1
                        str2 = re.findall("'([^']*)'", str1)
                        fromstr.append([str2[1], str2[3]])
                                       
                #Message field 'to'
                if data[p][3]:
                    y = 0
                    for t in data[p][3]:
                        str1 = str(data[p][3][y])
                        y = y+1
                        str2 = re.findall("'([^']*)'", str1)
                        tostr.append([str2[1], str2[3]])
                
                #Message field 'cc'
                if data[p][4]:
                    y = 0
                    for t in data[p][4]:
                        str1 = str(data[p][4][y])
                        y = y+1
                        str2 = re.findall("'([^']*)'", str1)
                        ccstr.append([str2[1], str2[3]])

                #Message field 'bcc'
                if data[p][5]:
                    y = 0
                    for t in data[p][5]:
                        str1 = str(data[p][5][y])
                        y = y+1
                        str2 = re.findall("'([^']*)'", str1)
                        bccstr.append([str2[1], str2[3]])
                
                
                #Insert into users table
                for n in fromstr:
                    try:
                        sql = "INSERT into Users (Email,UserName) Values (%s,%s)"
                        val = (n[0],n[1])
                        mycursor.execute(sql,val)
                        mydb.commit()
                    except:
                        print("duplicate")
                
                for n in tostr:
                    try:
                        sql = "INSERT into Users (Email,UserName) Values (%s,%s)"
                        val = (n[0],n[1])
                        mycursor.execute(sql,val)
                        mydb.commit()
                    except:
                        print("duplicate")
                
                for n in ccstr:
                    try:
                        sql = "INSERT into Users (Email,UserName) Values (%s,%s)"
                        val = (n[0],n[1])
                        mycursor.execute(sql,val)
                        mydb.commit()
                    except:
                        print("duplicate")

                for n in bccstr:
                    try:
                        sql = "INSERT into Users (Email,UserName) Values (%s,%s)"
                        val = (n[0],n[1])
                        mycursor.execute(sql,val)
                        mydb.commit()
                    except:
                        print("duplicate")

                        

            
                try:
                    if data[p][0]:
                        mid = str(data[p][0])

        
                    for n in fromstr:
                        try:
                            emailid = str(n[0])
                            try:
                                sql = "INSERT into Messages_From (MessageId,Email) Values (%s,%s)"
                                val = (mid,emailid)
                                mycursor.execute(sql,val)
                                mydb.commit()
                            except:
                                print("error in Insert into message_to")
                        except:
                            print("errror in phase 5.1")

                    
                    for n in tostr:
                        try:
                            emailid = str(n[0])
                            try:
                                sql = "INSERT into Messages_To (MessageId,Email) Values (%s,%s)"
                                val = (mid,emailid)
                                mycursor.execute(sql,val)
                                mydb.commit()
                            except:
                                print("error in Insert into message_to")
                        except:
                            print("errror in phase 5.2")
                    

                   
                    for n in ccstr:
                        try:
                            emailid = str(n[0])
                            try:
                                sql = "INSERT into Messages_Cc (MessageId,Email) Values (%s,%s)"
                                val = (mid,emailid)
                                mycursor.execute(sql,val)
                                mydb.commit()
                            except:
                                print("error in Insert into message_cc")
                        except:
                            print("errror in phase 5.3")
                    

                    
                    for n in bccstr:
                        try:
                            emailid = str(n[0])
                            try:
                                sql = "INSERT into Messages_Bcc (MessageId,Email) Values (%s,%s)"
                                val = (mid,emailid)
                                mycursor.execute(sql,val)
                                mydb.commit()
                            except:
                                print("error in Insert into message_bcc")
                        except:
                            print("errror in phase 5.4")
                    

                except:
                    print("errror in phase 5")
                
                
                #connections
                fromcount = len(fromstr)
                tocount = len(tostr)
                cccount = len(ccstr)
                bcccount = len(bccstr)
                
                for a in fromstr:
                    user1 = str(a[0])
                    for b in tostr:
                        user2 = str(b[0])
                        
                        try:
                            sql = "SELECT `Count`,`RelationType` FROM `Connection` WHERE (User1 = %s AND User2 = %s) OR (User1 = %s AND User2 = %s)"
                            val = (user1,user2,user2,user1)
                            mycursor.execute(sql, val)
                            myresult = mycursor.fetchall()
                            rr = len(myresult)
                        except:
                            print("error in fecthing connection")
                        else:
                            if(rr == 0):
                                sql = "INSERT into `Connection` (User1,User2,RelationType) Values (%s,%s,'Primary')"
                                val = (user1,user2)
                                mycursor.execute(sql, val)
                                mydb.commit()
                            else:
                                contype = myresult[0][1]
                                if((contype == 'Tertiary') or (contype == 'Secondary')):
                                    sql = "UPDATE `Connection` SET RelationType = 'Primary' WHERE (User1 = %s AND User2 = %s) OR (User1 = %s AND User2 = %s)"
                                    val = (user1,user2,user2,user1)
                                    mycursor.execute(sql,val)
                                    mydb.commit()

                                num = int(myresult[0][0]) + 1
                                sql = "UPDATE `Connection` SET `Count` = %s WHERE (User1 = %s AND User2 = %s) OR (User1 = %s AND User2 = %s)"
                                val = (num,user1,user2,user2,user1)
                                mycursor.execute(sql,val)
                                mydb.commit()
                                
                        

                    for b in ccstr:
                        user2 = str(b[0])
                        try:
                            sql = "SELECT `Count`,`RelationType` FROM `Connection` WHERE (User1 = %s AND User2 = %s) OR (User1 = %s AND User2 = %s)"
                            val = (user1,user2,user2,user1)
                            mycursor.execute(sql, val)
                            myresult = mycursor.fetchall()
                            rr = len(myresult)
                        except:
                            print("error in fecthing connection")
                        else:
                            if(rr == 0):
                                sql = "INSERT into `Connection` (User1,User2,RelationType) Values (%s,%s,'Secondary')"
                                val = (user1,user2)
                                mycursor.execute(sql, val)
                                mydb.commit()
                            else:
                                contype = myresult[0][1]
                                if(contype == 'Tertiary'):
                                    sql = "UPDATE `Connection` SET RelationType = 'Secondary' WHERE (User1 = %s AND User2 = %s) OR (User1 = %s AND User2 = %s)"
                                    val = (user1,user2,user2,user1)
                                    mycursor.execute(sql,val)
                                    mydb.commit()
                                
                                num = int(myresult[0][0]) + 1
                                sql = "UPDATE `Connection` SET `Count` = %s WHERE (User1 = %s AND User2 = %s) OR (User1 = %s AND User2 = %s)"
                                val = (num,user1,user2,user2,user1)
                                mycursor.execute(sql,val)
                                mydb.commit()
                        

                    for b in bccstr:
                        user2 = str(b[0])
                        try:
                            sql = "SELECT `Count`,`RelationType` FROM `Connection` WHERE (User1 = %s AND User2 = %s) OR (User1 = %s AND User2 = %s)"
                            val = (user1,user2,user2,user1)
                            myresult = mycursor.fetchall()
                            rr = len(myresult)
                        except:
                            print("error in fecthing connection")
                        else:
                            if(rr == 0):
                                sql = "INSERT into `Connection` (User1,User2,RelationType) Values (%s,%s,'Tertiary')"
                                val = (user1,user2)
                                mycursor.execute(sql, val)
                                mydb.commit()
                            
                            else:
                                num = int(myresult[0][0]) + 1
                                sql = "UPDATE `Connection` SET `Count` = %s WHERE (User1 = %s AND User2 = %s) OR (User1 = %s AND User2 = %s)"
                                val = (num,user1,user2,user2,user1)
                                mycursor.execute(sql,val)
                                mydb.commit()
                        
                            
                del(fromstr)
                del(tostr)
                del(ccstr)
                del(bccstr)
        except Exception as e:
            print("phase 3 error")
            print(e)

            
        
            
        try:
            for message in x:
                sql = "UPDATE NylasAccounts SET LastMessageId = %s WHERE Email = %s"
                val = (message.id,nylas.account.email_address)
                mycursor.execute(sql,val)
                mydb.commit()
                break
            print("last messageid updated in db")
            print("\n\n")
        except:
            print("last messageid not updated")
        
        


    except:
        sql = "UPDATE NylasAccounts SET AuthorizedStatus = 'FALSE' WHERE Token = %s"
        val = (j,)
        mycursor.execute(sql,val)
        mydb.commit()
        print("Account Unauthorized")  

    del(data)
    
mydb.close()




