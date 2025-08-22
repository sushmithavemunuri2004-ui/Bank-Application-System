import mysql.connector
def viewall():
    try:
        con=mysql.connector.connect(host = 'localhost',user='root',password='2004',auth_plugin='mysql_native_password',database='bankproject')
        mycursor=con.cursor()
        mycursor.execute('SELECT * FROM Bank')
        for row in mycursor:
            print(row)
            records=mycursor.fetchall()
            print("Total number of records: ",mycursor.rowcount)
    except mysql.connector.Error as err:
        print("Something went wrong",err)

viewall()