import mysql.connector
from bankexcept import DepositError,WithdrawError,InSuffundError
bal=1000
def deposit():
    try:
        acno=int(input("Enter ur account number to deposit:"))
        con=mysql.connector.connect(host = 'localhost',user='root',password='2004',auth_plugin='mysql_native_password',database='bankproject')
        mycursor=con.cursor()
        damt=float(input("Enter deposit amount:"))
        global bal
        if(damt<=0):
            raise DepositError
        else:
            bal=bal+damt
            update_query = "UPDATE Bank SET Bal = Bal + %s WHERE ACno = %s"
            mycursor.execute(update_query, (bal,damt))
            con.commit()
            print("\t Your account is credited with INR:{}".format(bal))
    except mysql.connector.Error as err:
        print("Something went wrong",err)
    except DepositError:
        print("\t Dont enter -ve amount and alphanumps")
deposit()



def withdraw():
    try:
        con=mysql.connector.connect(host = 'localhost',user='root',password='2004',auth_plugin='mysql_native_password',database='bankproject')
        mycursor=con.cursor()
        wamt=float(input("Enter withdraw amount:"))
        global bal
        if(wamt<=0):
            raise WithdrawError
        elif((wamt+500)>bal):
            raise InSuffundError
        else:
            bal=bal-wamt
            update_query = "UPDATE Bank SET Bal = Bal + %s WHERE ACno = %s"
            mycursor.execute(update_query, (bal, wamt))
            con.commit()
            print("updated sucessfully")
            print("\t Your account is Debited with INR:{}".format(bal))
    except mysql.connector.Error as err:
        print("Something went wrong",err)
    except WithdrawError:
        print("\t Dont enter -ve amount,zeros and alphanumps")
    except InSuffundError:
        print("\t your account doesnot contain fund")

withdraw()

def balenq():
    print("\t Your account balance with INR:{}".format(bal))

balenq()
