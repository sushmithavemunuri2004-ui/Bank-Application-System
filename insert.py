import mysql.connector
def insert():
    while(True):
        try:
            con=mysql.connector.connect(host = 'localhost',user='root',password='2004',auth_plugin='mysql_native_password',database='bankproject')
            mycursor=con.cursor()
            Acno=int(input("Enter your account number:"))
            CName=input("Enter your name:")
            Bal=int(input("Enter your balance:"))
            Pin=int(input("Enter your pin:"))
            Adcno=int(input("Enter your Aadhar number:"))
            Pan=int(input("Enter your PAN number:"))
            insert_query = "INSERT INTO Bank values(%d,'%s',%d,%d,%d,%d)"%(Acno,CName,Bal,Pin,Adcno,Pan)
            mycursor.execute(insert_query)
            con.commit()
            mycursor.execute('show tables')
            print("Account details inserted successfully")
            ch=input("Do you  want to insert another account(yes/no):")
            if ch.lower() == 'no':
                print("Thank you for using this service")
                break
        except mysql.connector.Error as err:
            print("Something went wrong",err)
    
insert()