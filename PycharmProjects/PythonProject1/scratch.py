import random
import mysql.connector
import logging
import os
class NewError(Exception):
    pass
log_file = os.path.abspath("banklog.txt")
logging.basicConfig(
    filename = "banklog.txt",
    level = logging.INFO,
    format = "%(asctime)s - %(levelname)s - %(message)s",
    datefmt = "%Y %m %d %H %M %S"
)
print(f"logging to: {log_file}")
class bank:
    def __init__(self):

        self.con = mysql.connector.connect(
            host="localhost",
            user="root",
            password="Harshit@1234",
            database="bank"
        )

        self.cursor = self.con.cursor()

    def detiails(self):
        det = input("Enter the details (Name,Age,City,Create a password,Create a pin): ").split()
        account_no = random.randint(1000000000, 9999999999)
        name,age,city,password,pin = det

        sql = "insert into information(name,age,city,account_number,balance,password,pin) values(%s,%s,%s,%s,%s,%s,%s)"
        values = (name,int(age),city,account_no,0,password,pin)
        fol_path = r"C:\Users\harsh\OneDrive\Desktop\new\bankdata.txt.txt"
        with open (fol_path,"a") as file:
           a =  file.write(f"{name}  |  {age}  |  {city}  |  {account_no}  |  {password}  |  {pin}")
        print("Your account added sucessfully , Your account number is", account_no)

        self.cursor.execute(sql,values)
        self.con.commit()

    def manager(self):
        det = input("Enter your details(Name,Age,City,Create a password): ")
        ID = random.randint(1000,9999)

        Name,Password,Salary,Age,City = det

        sql = "insert into manager(Id,Name,Password,Salary,Age,City) values(%s,%s,%s,0,%s,%s)"
        values = (int(ID),Name,Password,int(Salary),int(Age),City)

        self.cursor.execute(sql,values)
        self.con.commit()

    def admin(self):

        det = input("Enter your details(Name,password,age,city): ").split()
        ID = random.randint(100000, 999999)

        Name, Password,Age, City = det

        print(f"Admin added sucessfully ID is {ID}")

        sql = "insert into admin(ID,Name,Password,Age,City,Salary) values(%s,%s,%s,%s,%s,0)"
        values = (int(ID),Name,Password,int(Age), City,0)

        self.cursor.execute(sql, values)
        self.con.commit()
    def maintance(self):
        det = input("Enter the deatils(Name,password,age,city").split()
        ID = random.randint(10000,99999)

        Name, Password, Age, City = det

        print(f"Maintaince added sucesfully ID is {ID}")

        sql = "insert into maintaince(ID,Name,Age,City,Password,Salary) values(%s,%s,%s,%s,%s,0)"
        values = int(int(ID),Name,int(Age),City,Password,0)

        self.cursor.execute(sql,values)
        self.con.commit()


    def operation(self):
        take_inp = input("Enter what are you(User,Admin,Manager,Maintance): ")
        if(take_inp == 'Admin'):
            Id = int(input("Enter the id number: "))
            admin_password = input("Enter your password: ")
            self.cursor.execute("select Password from admin where ID = %s",(Id,))
            manager_info = self.cursor.fetchone()
            pas = manager_info[0]
            if(pas == admin_password):


              ope = input("What you want to do [Add User,Info of Account,Account close]: ")

              if(ope == 'Add User'):

                 self.detiails()

              elif(ope == 'Info of Account'):
                 try:
                    inf = int(input("Enter the Account number: "))
                    pas = input("Enter your password: ")
                    logging.info(f"user {inf} is entered for information")
                    self.cursor.execute("SELECT * FROM information WHERE account_number = %s", (inf,))
                    account_info = self.cursor.fetchone()
                    password = account_info[5]

                    if(pas == password):

                       print(f"Name: {account_info[0]}, Age: {account_info[1]},City: {account_info[2]}, Account_number: {account_info[3]}, Balance: {account_info[4]}")
                    else:
                       print("Password is wrong")
                 except ValueError:
                    print("rewrite your account number only intergers!!!")
                 except Exception:
                    print("there ia a error refill!!!")

              elif (ope == 'Account close'):
                 try:
                   con = input("Are you sure: ")
                   if con == 'yes':
                       tke = int(input("Enter your account number: "))
                       zin = int(input("Enter your pin: "))
                       passw = input("Enter your password: ")

                       self.cursor.execute("SELECT pin, password FROM information WHERE account_number = %s", (tke,))
                       account_info = self.cursor.fetchone()

                       if account_info:  # Check if account exists
                           pin, password = account_info

                           if pin == zin and password == passw:
                               con2 = input(
                                   "This is for last confirmation. Do you want to delete your account? (yes/no): ")
                               if con2 == 'yes':
                                   self.cursor.execute("DELETE FROM information WHERE account_number = %s", (tke,))
                                   self.con.commit()
                                   logging.info(f"The account {tke} is deleted")
                                   print(f"Your account {tke} has been deleted.")
                               elif con2 == 'no':
                                   print(f"Process stopped. Account {tke} is not deleted.")
                           else:
                               print("Incorrect password or pin!")
                       else:
                           print("Account number not found!")

                   elif con == 'no':
                       print("Process stopped.")
                 except ValueError:
                   print("Enter valid credentials!")
            elif(pas != admin_password):
               print("Wrong pasword")

        if (take_inp == 'Manager'):
            Id = int(input("Enter the id number: "))
            password_manager = input("Enter your password: ")
            self.cursor.execute("select Password from manager where ID = %s", (Id,))
            manager_info = self.cursor.fetchone()
            pas = manager_info[0]
            if (pas == password_manager):

                ope = input(
                    "What you want to do [Add User,Account close,Add Admin,Add maintance,Add salary,Increment salary]: ")

                if (ope == 'Add account'):

                    self.detiails()

                elif(ope == 'Add Admin'):

                    self.admin()

                elif(ope == 'Add maintance'):

                    self.maintance()

                elif(ope == 'Add salary'):

                    manager_id = int(input(("Enter your id: ")))
                    manager_pass = input("Enter your password: ")

                    self.cursor.execute("select Password from manager where Id = %s",(manager_id,))
                    manager_pass_info = self.cursor.fetchone()
                    if(manager_pass == manager_pass_info[0]):
                        take_inp2 = input("Admin/Maintaince")
                        if(take_inp2 == 'Admin'):
                             salary_ope = int(input("Enter the id for employee: "))
                             update_sal = int(input("Enter the amount to update/add the salary: "))
                             logging.info(f"Manager {manager_id} transfer the salary to admin {salary_ope}")

                             self.cursor.execute("update admin set Salary = COALESCE(Salary, 0) + %s where ID = %s", (update_sal, salary_ope))
                             self.con.commit()

                             self.cursor.execute("select Salary from admin where ID = %s",(salary_ope,))
                             new_sal = self.cursor.fetchone()[0]
                             print(f"Salary updated sucesfully now salary is {new_sal}: ")
                        elif(take_inp2 == 'Maintaince'):
                            salary_ope = int(input("Enter the id for employee: "))
                            update_sal = int(input("Enter the amount to update/add the salary: "))
                            logging.info(f"Manager {manager_id} transfer the salary to maintaince {salary_ope}")

                            self.cursor.execute("update maintaince set Salary = COALESCE(Salary, 0) + %s where ID = %s",
                                                (update_sal, salary_ope))
                            self.con.commit()

                            self.cursor.execute("select Salary from maintaince where ID = %s", (salary_ope,))
                            new_sal = self.cursor.fetchone()[0]
                            print(f"Salary updated sucesfully now salary is {new_sal}: ")


                elif (ope == 'Account close'):
                    try:
                        con = input("Are you sure: ")
                        if con == 'yes':
                            tke = int(input("Enter your account number: "))
                            zin = int(input("Enter your pin: "))
                            passw = input("Enter your password: ")

                            self.cursor.execute("SELECT pin, password FROM information WHERE account_number = %s",
                                                (tke,))
                            account_info = self.cursor.fetchone()

                            if account_info:
                                pin, password = account_info

                                if pin == zin and password == passw:
                                    con2 = input(
                                        "This is for last confirmation. Do you want to delete your account? (yes/no): ")
                                    if con2 == 'yes':
                                        self.cursor.execute("DELETE FROM information WHERE account_number = %s", (tke,))
                                        self.con.commit()
                                        logging.info(f"The account {tke} is deleted")
                                        print(f"Your account {tke} has been deleted.")
                                    elif con2 == 'no':
                                        print(f"Process stopped. Account {tke} is not deleted.")
                                else:
                                    print("Incorrect password or pin!")
                            else:
                                print("Account number not found!")

                        elif con == 'no':
                            print("Process stopped.")
                    except ValueError:
                        print("Enter valid credentials!")
                elif(ope == 'Increment salary'):
                    try:

                        take_id = int(input("Enter your id: "))
                        take_guy = input("Admin/Maintaince")
                        if(take_guy == 'Admin'):
                            take_empid = int(input("Enter admin id for increment: "))
                            take_incr = int(input("Enter the percentage of increment: "))
                            self.cursor.execute("update admin set Salary = Salary + (Salary * %s / 100) where ID = %s",(take_incr,take_empid))
                            self.con.commit()
                            logging.info(f"Manager {take_id} increment salary by {take_incr}% of admin {take_empid}")
                            print("Increment sucesfully")
                        elif(take_guy == 'Maintaince'):

                            take_empid = int(input("Enter maintaince id for increment: "))
                            take_incr = int(input("Enter the percentage of increment: "))
                            self.cursor.execute("update maintaince set Salary = Salary + (Salary * %s / 100) where ID = %s",
                                                (take_incr, take_empid))
                            self.con.commit()
                            logging.info(f"Manager {take_id} increment salary by {take_incr}% of maintaince {take_empid}")
                            print("Increment sucesfully")

                    except ValueError:
                        print("wrong credientials")



            elif (pas != password_manager):
                print("Wrong pasword")


        if (take_inp == 'User'):
            Id = int(input("Enter the account number: "))
            user_password = input("Enter your password: ")
            self.cursor.execute("select password from information where account_number = %s", (Id,))
            manager_info = self.cursor.fetchone()
            pas = manager_info[0]
            if (pas == user_password):

                ope = input(
                    "What you want to do [Transfer the amount,Info of Account,Add balance,Take money,Account close,Apply for loan,Pay for loan,Apply for atm,Change the pin]: ")

                if (ope == 'Info of Account'):
                    try:
                        inf = int(input("Enter the Account number: "))
                        pas = input("Enter your password: ")
                        logging.info(f"user {inf} is entered for information")
                        self.cursor.execute("SELECT * FROM information WHERE account_number = %s", (inf,))
                        account_info = self.cursor.fetchone()
                        password = account_info[5]

                        if (pas == password):

                            print(
                                f"Name: {account_info[0]}, Age: {account_info[1]},City: {account_info[2]}, Account_number: {account_info[3]}, Balance: {account_info[4]}")
                        else:
                            print("Password is wrong")
                    except ValueError:
                        print("rewrite your account number only intergers!!!")
                    except Exception:
                        print("there ia a error refill!!!")
                elif(ope == 'Transfer the amount'):
                    try:
                        take_mon = int(input("Enter the amount: "))
                        take_acc = int(input("Enter your account number: "))
                        self.cursor.execute("select balance from information where account_number = %s",(take_acc,))
                        a = self.cursor.fetchone()[0]
                        for_acc = int(input("Enter the account number for  transfer: "))

                        if(a<take_mon):
                            print("low balance")
                        else:
                             take_pin = int(input("Enter your pin: "))
                             self.cursor.execute("select pin from information where account_number =%s",(take_acc,))
                             b = self.cursor.fetchone()[0]
                             if(b == take_pin):
                                 self.cursor.execute("update information set balance = balance + %s where account_number = %s",(take_mon,for_acc))
                                 self.cursor.execute("update information set balance = balance - %s where account_number = %s",(take_mon,take_acc))
                                 self.con.commit()
                                 print("Transaction completed")
                                 logging.info(f"The user {take_acc} transfer amount: {take_mon} to user {for_acc}")
                             else:
                                 print("Wrong pin")

                    except ValueError:
                        print("wrong crediantials")




                elif(ope == 'Apply for loan'):
                    try:
                      take_amount = int(input("Enter your amount for loan: "))
                      if(take_amount > 500000):
                        print("Conselt to manager for it")
                      else:

                        name = input("Enter the laon holder name: ")
                        account_no = int(input("Enter the loan holder account number: "))
                        type_loan = input("Enter the loan type: ")

                        sql = "insert into loan(name,account_number,current_loan,paid_loan,loan_type) values(%s,%s,%s,%s,%s)"
                        values = (name,int(account_no),int(take_amount),0,type_loan)
                        self.cursor.execute(sql,values)
                        self.con.commit()
                        self.cursor.execute("update information set current_loan = COALESCE(current_loan, 0) + %s where account_number = %s",(take_amount,account_no))
                        self.con.commit()
                        logging.info(f"User {account_info} applied the loan of amount: {take_amount} of loan type {type_loan}")
                        print("Loan applied!!")
                    except ValueError:
                        print("wrong crediantials try again!!")



                elif (ope == 'Add balance'):
                    try:
                        ind = int(input("Enter your account number: "))
                        pii = int(input("Enter your pin: "))

                        self.cursor.execute("SELECT pin FROM information WHERE account_number = %s", (ind,))
                        account_info = self.cursor.fetchone()
                        pin = account_info[0]

                        if (pii == pin):
                            pay = int(input("Enter the amount "))
                            logging.info(f"user {ind} passes {pay} into the account")

                            self.cursor.execute(
                                "update information set balance = balance + %s where account_number = %s", (pay, ind))
                            self.con.commit()

                            self.cursor.execute("select balance from information where account_number = %s", (ind,))
                            new_balance = self.cursor.fetchone()[0]

                            print("Account updated! New balance is:", new_balance)
                            logging.warning(f"user {ind} added more than 5 millon")
                        else:
                            print("Pin is incorrect")
                    except ValueError:
                        print("write only in intergers!!")
                    except Exception:
                        print("there a error retry!!!")

                elif (ope == 'Take money'):
                    try:
                        ace = int(input("Input the account number: "))
                        pit = int(input("Enter the pin: "))

                        self.cursor.execute("select pin from information where account_number = %s", (ace,))
                        account_info = self.cursor.fetchone()

                        pin = account_info[0]
                        if (pit == pin):
                            tak = int(input("Enter the amount: "))
                            logging.info(f"user {ace} takes {tak} from the account")
                            logging.warning(f" user {ace} tries to take more than 2 millon")

                            self.cursor.execute(
                                "update information set balance = balance - %s where account_number = %s", (tak, ace))
                            self.con.commit()

                            self.cursor.execute("SELECT balance FROM information WHERE account_number = %s", (ace,))
                            new_balance = self.cursor.fetchone()[0]
                            print("Amount withdrawn! New balance is:", new_balance)
                    except ValueError:
                        print("Only intergers")
                    except Exception:
                        print("there's a error retry!!!")
                elif (ope == 'Account close'):
                    try:
                        con = input("Are you sure: ")
                        if con == 'yes':
                            tke = int(input("Enter your account number: "))
                            zin = int(input("Enter your pin: "))
                            passw = input("Enter your password: ")

                            self.cursor.execute("SELECT pin, password FROM information WHERE account_number = %s",
                                                (tke,))
                            account_info = self.cursor.fetchone()

                            if account_info:  # Check if account exists
                                pin, password = account_info

                                if pin == zin and password == passw:
                                    con2 = input(
                                        "This is for last confirmation. Do you want to delete your account? (yes/no): ")
                                    if con2 == 'yes':
                                        self.cursor.execute("DELETE FROM information WHERE account_number = %s", (tke,))
                                        self.con.commit()
                                        logging.info(f"The account {tke} is deleted")
                                        print(f"Your account {tke} has been deleted.")
                                    elif con2 == 'no':
                                        print(f"Process stopped. Account {tke} is not deleted.")
                                else:
                                    print("Incorrect password or pin!")
                            else:
                                print("Account number not found!")

                        elif con == 'no':
                            print("Process stopped.")
                    except ValueError:

                       print("Enter valid credentials!")
                elif(ope == 'Change the pin'):
                    Acc_no = int(input("Enter your account number: "))
                    Curr_pin = int(input("Enter your pin: "))

                    self.cursor.execute("select pin from information where account_number = %s",(Acc_no,))
                    a = self.cursor.fetchone()[0]

                    if(Curr_pin == a):

                        New_pin = int(input("Enter your new pin: "))
                        self.cursor.execute("update information set pin =%s where account_number = %s",(New_pin,Acc_no))
                        self.con.commit()

                        print(f"Your pin is sucessfully changed")
                elif(ope ==  'Pay for loan'):

                     take_money = int(input("Enter the amount for payment: "))
                     take_acc = int(input("Enter the account number where to do transaction: "))
                     self.cursor.execute("select balance from information where account_number = %s",(take_acc,))
                     b = self.cursor.fetchone()[0]
                     if(take_money>b):
                         print("Transaction canceled due to low balance")
                     else:

                        type_loan = input("Enter the type: ")
                        self.cursor.execute("update information set balance = balance - %s where account_number = %s",(take_money,take_acc))
                        self.con.commit()
                        self.cursor.execute("update loan set current_loan = current_loan - %s where account_number = %s and loan_type = %S",(take_money,take_acc,type_loan))
                        self.con.commit()
                        self.cursor.execute("update loan set paid_loan = paid_loan + %s where account_number = %s and loan_type = %s",(take_money,take_acc,type_loan))
                        self.con.commit()
                        logging.info(f"User {take_acc} paid the loan of {type_loan} of amount: {take_money}")
                        print("Amount updated")
                elif(ope == 'Apply for atm'):
                    take_acc = int(input("Enter your account number where you want to link: "))
                    atm_nu = random.randint(100000000000,999999999999)
                    create_pin = int(input("Create your ATM pin: "))
                    self.cursor.execute("update information set ATM = COALESCE(ATM, 0) + %s where account_number = %s",(atm_nu,take_acc))
                    self.con.commit()
                    logging.info(f"User {take_acc} have atm , atm number is {atm_nu}")
                    print(f"The atm is sucesfully applied the atm number is {atm_nu} ")


            elif (pas != user_password):
                print("Wrong pasword")
        if(take_inp == 'Maintance'):
            take_mainid = int(input("Enter your ID: "))
            take_mainpass = input("Enter your password: ")

            self.cursor.execute("select Password from maintance where ID = %s",(take_mainid,))
            passwd = self.cursor.fetchone()[0]
            if(passwd == take_mainpass):
                file_1 = r"C:\Users\harsh\PycharmProjects\PythonProject1\banklog.txt"
                opera = input("Enter what you want to do [show logs]: ")
                if(opera == 'show logs'):
                    with open(file_1,"r") as file:
                        logs = file.read()
                        print(logs)

bnk = bank()
while True :
    bnk.operation()


