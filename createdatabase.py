import mysql.connector
con=mysql.connector.connect(
    host="localhost",
    user="root",
    password="2004",
    auth_plugin='mysql_native_password'
)

if con.is_connected():
    print("connection established")
mycursor=con.cursor()
mycursor.execute('create database bankproject')
print(mycursor)
