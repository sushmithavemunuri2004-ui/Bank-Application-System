from bankexcept import DepositError,WithdrawError,InSuffundError
from bankmenu import menu
from viewall import viewall
from insert import insert
from pingenerate import pingenerate,pinupdate
from deposit import deposit,withdraw,balenq
while(True):
    try:
        menu()
        ch=int(input("Enter your choice:"))
        match(ch):
            case 1:
                viewall()
            case 2:
                insert()
            case 3:
                try:
                    pingenerate()
                except ValueError as e:
                    print("Donot enter alnums and strs for pin",e) 
                    pinupdate()
            case 4:
                try:
                    deposit()
                except DepositError as e:
                    print("Somrthing went  wrong in deposit",e)
                    ()
            case 5:
                try:
                    withdraw()
                except (WithdrawError,InSuffundError) as e:
                    print("Something went wrong in withdraw",e)
            case 6:
                balenq()
            case 7:
                print("Thx for using this project")
            case __:
                print("\t Your selection of operation is wrong--try again")
    except ValueError:
        print("\t Donot enter alnums ,strs and symbols for choice--try again")