import mysql.connector
def open():
    try:
        con=mysql.connector.connect(host = 'localhost',user='root',password='2004',auth_plugin='mysql_native_password',database='bankproject')
        mycursor=con.cursor()
        mycursor.execute('create table Bank(ACno int(15),CName varchar(15),Bal int(10),Pin int(5),Adcno int(12),Pan int(10))')
        mycursor.execute('show table')
        for x in mycursor:
             print("x")
    except mysql.connector.Error as err:
        print("Something went wrong",err)
    
open()