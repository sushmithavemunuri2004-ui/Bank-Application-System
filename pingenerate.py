import mysql.connector
import random
def pingenerate():
    try:
        acno=int(input("Enter a account number to generate pin:"))
        con=mysql.connector.connect(host = 'localhost',user='root',password='2004',auth_plugin='mysql_native_password',database='bankproject')
        mycursor=con.cursor()
        new_pin = random.randint(1000, 9999)
        update_query = "UPDATE Bank SET Pin = %s WHERE ACno = %s"
        mycursor.execute(update_query, (new_pin, acno))
        con.commit()
        print("Pin is generated successfully")
    except mysql.connector.Error as err:
        print("Something went wrong",err)
pingenerate()

def pinupdate():
    try:
        acno=int(input("Enter a account number to update pin:"))
        con=mysql.connector.connect(host = 'localhost',user='root',password='2004',auth_plugin='mysql_native_password',database='bankproject')
        mycursor=con.cursor()
        new_pin = random.randint(1000, 9999)
        update_query = "UPDATE Bank SET Pin = %s WHERE ACno = %s"
        mycursor.execute(update_query, (new_pin, acno))
        con.commit()
        print("Pin is updated successfully")
    except mysql.connector.Error as err:
        print("Something went wrong",err)
pinupdate()