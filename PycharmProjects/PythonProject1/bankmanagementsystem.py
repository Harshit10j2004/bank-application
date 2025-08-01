import random
import mysql.connector
import logging
import os
import qrcode
from dotenv import load_dotenv
import smtplib
from email.mime.text import MIMEText


class NewError(Exception):
    pass

logger = logging.getLogger("Banklogger")

logger.setLevel(logging.DEBUG)

info_handeler = logging.FileHandler("bank_info.log")
info_handeler.setLevel(logging.INFO)
info_handeler.addFilter(lambda record: record.levelno == logging.INFO)

warning_handler = logging.FileHandler("bank_imp.logs")
warning_handler.setLevel(logging.WARNING)

formats = logging.Formatter("%(asctime)s - %(levelname)s - %(message)s")

info_handeler.setFormatter(formats)
warning_handler.setFormatter(formats)

logger.addHandler(info_handeler)
logger.addHandler(warning_handler)


class bank:
    def __init__(self):
        load_dotenv(r"C:\Users\harsh\harshit\database.env")

        self.logger = logger

        self.con = mysql.connector.connect(
            host= os.getenv('DB_host'),
            user = os.getenv('DB_user'),
            password = os.getenv('DB_password'),
            database = os.getenv('DB_database')

        )

        self.cursor = self.con.cursor()

        self.sender = 'hg079567@gmail.com'
        self.app_password = 'uygfnecdffsbckpm'


    def qrmaker(self,data):

        qr = qrcode.QRCode(
            version = 1,
            error_correction = qrcode.constants.ERROR_CORRECT_L,
            box_size = 10,
            border = 4
        )

        qr.add_data(data)
        qr.make(fit = True)

        img = qr.make_image(fill_colour = 'black' , back_colour = 'white')




    def otp(self,email):

        try:

            otp = random.randint(100000, 999999)

            subject = f"Latix_pay OTP"
            body = (f"YOUR OTP IS {otp} \n Please do not share this with anyone, \n Thank you \n team latix_pay")

            message = MIMEText(body, "plain")
            message['Subject'] = subject
            message['From'] = self.sender
            message['To'] = email

            try:
                with smtplib.SMTP("smtp.gmail.com", 587) as server:
                    server.starttls()
                    server.login(self.sender, self.app_password)
                    server.sendmail(self.sender, email, message.as_string())

            except Exception as e:
                print(e)

            return otp

        except Exception as e:

            print(e)

    def detiails(self):
        name = input("Enter the name: ")
        age = int(input("Enter the age: "))
        email = input("Enter you email: ")

        otp1 = int(input("Enter the otp: "))
        real_otp = self.otp(email)

        if(otp1 == real_otp):
            city = input("Enter the branch city: ")
            password = input("Create a strong password: ")
            while True:
                pin_1 = int(input("Create a 4 digit pin: "))
                if pin_1.isdigit() and len(pin_1) == 4:
                    pin = int(pin_1)
                    break
                else:
                    print("pin length should be four digit and only interger allowed")
            while True:
                account_no = random.randint(1000000000, 9999999999)
                self.cursor.execute(f"select account_number from information where account_number = %s",(account_no,))
                if not self.cursor.fetchone():
                    break


            sql = "insert into information(name,age,city,account_number,balance,password,pin,email) values(%s,%s,%s,%s,%s,%s,%s,%s)"
            values = (name,int(age),city,account_no,0,password,pin,email)

            print("Your account added sucessfully , Your account number is", account_no)

            self.cursor.execute(sql,values)
            self.con.commit()

            return account_no
        else:
            print("wrong otp")

    def manager(self):

        while True:
            ID = random.randint(1000,9999)
            self.cursor.execute("select ID from manager where ID = %s",(ID,))

            if not self.cursor.fetchone():
                break

        Name = input("Enter your name: ")
        email = input("Enter you email: ")

        otp1 = int(input("Enter the otp: "))
        real_otp = self.otp(email)

        if (otp1 == real_otp):
            Age = int(input("Enter your age: "))
            Password = input("Create a strong password: ")
            City = input("Enter the city of the branch: ")
            Salary = int(input("Update your salary: "))


            sql = "insert into manager(Id,Name,Password,Salary,Age,City,email) values(%s,%s,%s,0,%s,%s,%s)"
            values = (int(ID),Name,Password,int(Salary),int(Age),City,email)

            self.cursor.execute(sql,values)
            self.con.commit()

    def admin(self):
        while True:
            ID_admin = random.randint(100000, 999999)

            self.cursor.execute("select ID from admin where ID = %s",(ID_admin,))
            if not self.cursor.fetchone():
                break

        Name = input("Enter the name ")
        email = input("Enter you email: ")

        otp1 = int(input("Enter the otp: "))
        real_otp = self.otp(email)

        if (otp1 == real_otp):
            Age = int(input("Enter the age: "))
            City = input("Enter the branch city: ")
            Password = input("Create a strong password: ")

            print(f"Admin added sucessfully ID is {ID_admin}")

            sql = "insert into admin(ID,Name,Password,Age,City,Salary,email) values(%s,%s,%s,%s,%s,%s,%s)"
            values = (int(ID_admin),Name,Password,int(Age), City,0)

            self.cursor.execute(sql, values)
            self.con.commit()

            return ID_admin
    def maintance(self):
        while True:
            ID_maintance = random.randint(100000, 999999)

            self.cursor.execute("select ID from maintaince where ID = %s", (ID_maintance,))
            if not self.cursor.fetchone():
                break

        Name = input("Enter the name ")
        email = input("Enter you email: ")

        otp1 = int(input("Enter the otp: "))
        real_otp = self.otp(email)

        if (otp1 == real_otp):
            Age = int(input("Enter the age: "))
            City = input("Enter the branch city: ")
            Password = input("Create a strong password: ")


            print(f"Admin added sucessfully ID is {ID_maintance}")


        sql = "insert into maintaince(ID,Name,Age,City,Password,Salary,email) values(%s,%s,%s,%s,%s,%s,%s)"
        Age = int(Age)
        values = (int(ID_maintance),Name,Age,City,Password,0,email)

        self.cursor.execute(sql,values)
        self.con.commit()

        return ID_maintance
    def operation(self):
        take_inp = input("Enter what are you(User,Admin,Manager,Maintance): ")

        self.cursor.execute(
            """SELECT ROUND(SUM(data_length + index_length) / 1024 / 1024, 2) AS size_mb FROM information_schema.tables WHERE table_schema = 'bank';""")
        result = self.cursor.fetchone()[0]

        safe_limit = 100

        dangerous_limit = 250

        if result > safe_limit:

            self.logger.warning("Database size exceeds the safe size ")

        elif result > dangerous_limit:

            self.logger.critical("Database size exceeds the last limit ")


        if(take_inp == 'Admin'):
            Id = int(input("Enter the id number: "))
            admin_password = input("Enter your password: ")
            self.cursor.execute("select Password from admin where ID = %s",(Id,))
            manager_info = self.cursor.fetchone()
            pas = manager_info[0]
            if(pas == admin_password):

                self.cursor.execute(f"select email from infromation where id = %s",(Id,))
                otp_check = self.cursor.fetchone()[0]

                otp_take = int(input("Enter the otp: "))

                if(otp_take == otp_check):



                  print("Login sucesfully!!")
                  self.logger.info(f"Admin {Id} login to system")

                  while True:
                    ope = input("What you want to do [Add User,Info of Account,Account close,logout]: ")

                    if(ope == 'Add User'):

                        account_no = self.detiails()
                        print("User added sucessfully!!")
                        self.logger.info(f"admin {Id} add a user {account_no}")

                    elif(ope == 'Info of Account'):
                        try:
                            inf = int(input("Enter the Account number: "))
                            pas = input("Enter your password: ")
                            self.logger.info(f"Admin {Id} is entered for information")
                            self.cursor.execute("SELECT Password FROM admin WHERE account_number = %s", (inf,))
                            account_info = self.cursor.fetchone()
                            password = account_info[0]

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
                                tke = int(input("Enter the account number: "))
                                zin = int(input("Enter the pin: "))
                                passw = input("Enter the password: ")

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
                                       self.logger.info(f"The account {tke} is deleted by admin {Id}")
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

                    elif(ope == 'logout'):

                        print("loging out!!")

                        self.logger.info(f"Admin {Id} logout from system!!")


                        break
                else:
                    print("wrong otp")

            elif(pas != admin_password):
               print("Wrong pasword")

        if (take_inp == 'Manager'):
            Id = int(input("Enter the id number: "))
            password_manager = input("Enter your password: ")
            self.cursor.execute("select email from manager where id = %s",(Id,))
            email = self.cursor.fetchone()[0]


            self.cursor.execute("select Password from manager where ID = %s", (Id,))
            manager_info = self.cursor.fetchone()
            pas = manager_info[0]
            if (pas == password_manager):

                otp_take1 = int("Enter the otp: ")
                otp_check1 = self.otp(email)

                if(otp_take1 == otp_check1):

                    print("Sucessfully login!!")
                    self.logger.info(f"Manager {Id} login to system ")

                    while True:
                        ope = input(
                            "What you want to do [Add User,Account close,Add Admin,Add maintance,Add salary,Increment salary,logout]: ")

                        if (ope == 'Add account'):
                            account_no = self.detiails()
                            print("User added sucesfully")
                            self.logger.info(f"Manager {Id} added user {account_no}")

                        elif (ope == 'Add Admin'):
                            ID_admin = self.admin()
                            print("Admin added sucesfully")
                            self.logger.info(f"Manager {Id} added admin {ID_admin}")

                        elif (ope == 'Add maintance'):
                            ID_main = self.maintance()
                            print("Maintaince added sucesfully")
                            self.logger.info(f"Manager {Id} added maintance {ID_main}")

                        elif (ope == 'Add salary'):
                            manager_id = int(input(("Enter your id: ")))
                            manager_pass = input("Enter your password: ")

                            self.cursor.execute("select Password from manager where Id = %s", (manager_id,))
                            manager_pass_info = self.cursor.fetchone()
                            if (manager_pass == manager_pass_info[0]):
                                take_inp2 = input("Admin/Maintaince: ")
                                if (take_inp2 == 'Admin'):
                                    salary_ope = int(input("Enter the id for employee: "))
                                    update_sal = int(input("Enter the amount to update/add the salary: "))
                                    self.logger.info(
                                        f"Manager {manager_id} transfer the salary to admin {salary_ope} amount {update_sal}")

                                    self.cursor.execute("update admin set Salary = COALESCE(Salary, 0) + %s where ID = %s",
                                                        (update_sal, salary_ope))
                                    self.con.commit()

                                    self.cursor.execute("select Salary from admin where ID = %s", (salary_ope,))
                                    new_sal = self.cursor.fetchone()[0]
                                    print(f"Salary updated sucesfully now salary is {new_sal}: ")
                                elif (take_inp2 == 'Maintaince'):
                                    salary_ope = int(input("Enter the id for employee: "))
                                    update_sal = int(input("Enter the amount to update/add the salary: "))
                                    self.logger.info(
                                        f"Manager {manager_id} transfer the salary to maintaince {salary_ope} amount {update_sal}")

                                    self.cursor.execute(
                                        "update maintaince set Salary = COALESCE(Salary, 0) + %s where ID = %s",
                                        (update_sal, salary_ope))
                                    self.con.commit()

                                    self.cursor.execute("select Salary from maintaince where ID = %s", (salary_ope,))
                                    new_sal = self.cursor.fetchone()[0]
                                    print(f"Salary updated sucesfully now salary is {new_sal}: ")

                        elif (ope == 'Account close'):
                            try:
                                con = input("Are you sure[yes/no]: ")
                                if con == 'yes':
                                    tke = int(input("Enter the account number: "))
                                    zin = int(input("Enter the pin: "))
                                    passw = input("Enter the password: ")

                                    self.cursor.execute("SELECT pin, password FROM information WHERE account_number = %s",
                                                        (tke,))
                                    account_info = self.cursor.fetchone()

                                    if account_info:
                                        pin, password = account_info

                                        if pin == zin and password == passw:
                                            con2 = input(
                                                "This is for last confirmation. Do you want to delete your account? (yes/no): ")
                                            if con2 == 'yes':
                                                self.cursor.execute("DELETE FROM information WHERE account_number = %s",
                                                                    (tke,))
                                                self.con.commit()
                                                self.logger.info(f"The account {tke} is deleted by manager {Id}")
                                                print(f"Your account {tke} has been removed from bank.")
                                            elif con2 == 'no':
                                                print(f"Process stopped. Account {tke} is not removed.")
                                        else:
                                            print("Incorrect password or pin!")
                                    else:
                                        print("Account number not found!")

                                elif con == 'no':
                                    print("Process stopped.")
                            except ValueError:
                                print("Enter valid credentials!")

                        elif (ope == 'Increment salary'):
                            try:
                                take_id = int(input("Enter your id: "))
                                take_guy = input("Admin/Maintaince: ")
                                if (take_guy == 'Admin'):
                                    take_empid = int(input("Enter admin id for increment: "))
                                    take_incr = int(input("Enter the percentage of increment: "))
                                    self.cursor.execute(
                                        "update admin set Salary = Salary + (Salary * %s / 100) where ID = %s",
                                        (take_incr, take_empid))
                                    self.con.commit()
                                    self.logger.info(
                                        f"Manager {take_id} increment salary by {take_incr}% of admin {take_empid}")
                                    print("Increment sucesfully")
                                elif (take_guy == 'Maintaince'):
                                    take_empid = int(input("Enter maintaince id for increment: "))
                                    take_incr = int(input("Enter the percentage of increment: "))
                                    self.cursor.execute(
                                        "update maintaince set Salary = Salary + (Salary * %s / 100) where ID = %s",
                                        (take_incr, take_empid))
                                    self.con.commit()
                                    self.logger.info(
                                        f"Manager {take_id} increment salary by {take_incr}% of maintaince {take_empid}")
                                    print("Increment sucesfully")

                            except ValueError:
                                print("wrong credientials")

                        elif(ope == 'logout'):
                            print("logout sucessfully!!")

                            self.logger.info(f"manager {Id} logout from system")

                            break

                else:
                    print("Wrong otp")

            elif (pas != password_manager):
                print("Wrong pasword")

        if (take_inp == 'User'):
            Id = int(input("Enter the account number: "))
            user_password = input("Enter your password: ")
            self.cursor.execute("select password from information where account_number = %s", (Id,))
            manager_info = self.cursor.fetchone()
            pas = manager_info[0]

            email = self.cursor.execute("select * from information where account_number = %s",(Id,))
            if (pas == user_password):

                otp_take3 = int(input("enter the otp: "))
                otp_check3 = self.otp(email)

                if(otp_check3 == otp_take3):

                    ope = input(
                        "What you want to do [Transfer the amount,Info of Account,Add balance,Take money,Account close,Apply for loan,Pay for loan,Apply for atm,Change the pin]: ")

                    if (ope == 'Info of Account'):
                        try:

                            pas = input("Enter your password: ")
                            self.logger.info(f"user {Id} is entered for information")
                            self.cursor.execute("SELECT * FROM information WHERE account_number = %s", (Id,))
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

                            self.cursor.execute("select balance from information where account_number = %s",(Id,))
                            a = self.cursor.fetchone()[0]
                            for_acc = int(input("Enter the account number for  transfer: "))

                            if(a<take_mon):
                                print("low balance")
                            else:
                                 take_pin = int(input("Enter your pin: "))
                                 self.cursor.execute("select pin from information where account_number =%s",(Id,))
                                 b = self.cursor.fetchone()[0]
                                 if(b == take_pin):
                                     self.cursor.execute("update information set balance = balance + %s where account_number = %s",(take_mon,for_acc))
                                     self.cursor.execute("update information set balance = balance - %s where account_number = %s",(take_mon,Id))
                                     self.con.commit()
                                     print("Transaction completed")
                                     self.logger.info(f"The user {Id} transfer amount: {take_mon} to user {for_acc}")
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
                            self.logger.info(f"User {account_no} applied the loan of amount: {take_amount} of loan type {type_loan}")
                            print("Loan applied!!")
                        except ValueError:
                            print("wrong crediantials try again!!")



                    elif (ope == 'Add balance'):
                        try:

                            pii = int(input("Enter your pin: "))

                            self.cursor.execute("SELECT pin FROM information WHERE account_number = %s", (Id,))
                            account_info = self.cursor.fetchone()
                            pin = account_info[0]

                            if (pii == pin):
                                pay = int(input("Enter the amount "))
                                self.logger.info(f"user {Id} passes {pay} into the account")

                                self.cursor.execute(
                                    "update information set balance = balance + %s where account_number = %s", (pay, Id))
                                self.con.commit()

                                self.cursor.execute("select balance from information where account_number = %s", (Id,))
                                new_balance = self.cursor.fetchone()[0]

                                print("Account updated! New balance is:", new_balance)
                                self.logger.info(f"user {Id} added more than 5 millon")
                            else:
                                print("Pin is incorrect")
                        except ValueError:
                            print("write only in intergers!!")
                        except Exception:
                            print("there a error retry!!!")

                    elif (ope == 'Take money'):
                        try:

                            pit = int(input("Enter the pin: "))

                            self.cursor.execute("select pin from information where account_number = %s", (Id,))
                            account_info = self.cursor.fetchone()

                            pin = account_info[0]
                            if (pit == pin):
                                tak = int(input("Enter the amount: "))
                                self.logger.info(f"user {Id} takes {tak} from the account")
                                self.logger.info(f" user {Id} tries to take more than 2 millon")

                                self.cursor.execute(
                                    "update information set balance = balance - %s where account_number = %s", (tak, Id))
                                self.con.commit()

                                self.cursor.execute("SELECT balance FROM information WHERE account_number = %s", (Id,))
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
                                            self.logger.info(f"The account {tke} is deleted")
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

                        Curr_pin = int(input("Enter your pin: "))

                        self.cursor.execute("select pin from information where account_number = %s",(Id,))
                        a = self.cursor.fetchone()[0]

                        if(Curr_pin == a):

                            New_pin = int(input("Enter your new pin: "))
                            self.cursor.execute("update information set pin =%s where account_number = %s",(New_pin,Id))
                            self.con.commit()

                            self.logger.info(f"user {Id} changed the pin from {Curr_pin} to {New_pin}")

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
                            self.logger.info(f"User {take_acc} paid the loan of {type_loan} of amount: {take_money}")
                            print("Amount updated")
                    elif(ope == 'Apply for atm'):

                        atm_nu = random.randint(100000000000,999999999999)
                        create_pin = int(input("Create your ATM pin: "))
                        self.cursor.execute("update information set ATM = COALESCE(ATM, 0) + %s where account_number = %s",(atm_nu,Id))
                        self.con.commit()
                        self.logger.info(f"User {Id} have atm , atm number is {atm_nu}")
                        print(f"The atm is sucesfully applied the atm number is {atm_nu} ")


                else:
                    print("wrong otp")

            elif (pas != user_password):
                print("Wrong pasword")
        if(take_inp == 'Maintance'):
            take_mainid = int(input("Enter your ID: "))
            take_mainpass = input("Enter your password: ")

            self.cursor.execute("select Password from maintaince where ID = %s",(take_mainid,))
            result = self.cursor.fetchone()[0]

            self.cursor.execute("select email from maintaince where ID = %s",(take_mainid,))
            email = self.cursor.fetchone()[0]

            if(result == take_mainpass):

                otp_take4 = int(input("Enter the otp: "))
                otp_check4 = self.otp(email)

                if(otp_check4 == otp_take4):

                    file_1 = r"C:\Users\harsh\PycharmProjects\PythonProject1\bank_info.log"
                    file_2 = r"C:\Users\harsh\PycharmProjects\PythonProject1\bank_imp.log"
                    print("Logined sucessfully")
                    self.logger.info(f"Maintance {take_mainid} entered to system")
                    opera = input("Enter what you want to do [show logs,Create a new table]: ")
                    if(opera == 'show logs'):
                        which_file = input("Enter which log file want to see [info log/warning log]: ")
                        if which_file == 'info log':
                            with open(file_1,"r") as file:
                                logs = file.read()
                                print(logs)
                            self.logger.info(f"Maintaince {take_mainid} opened info logs")
                        elif which_file == 'warning log':
                            with open(file_2, "r") as file2:
                                logs2 = file2.read()
                                print(logs2)
                            self.logger.info(f"Maintaince {take_mainid} opened warning logs")


                    elif opera == 'Create a new table':

                        try:
                            take_table_name = input("Enter the table name: ")
                            take_column_number = int(input("Enter the total column: "))
                            columns = []

                            for i in range (take_column_number):
                                 take_column = input(f"Enter the column {i+1} name: ")
                                 take_column_datatype = input(f"Enter the datatype{i+1} of the column: ")

                                 columns.append(f"{take_column} {take_column_datatype}")

                            column_final = ", ".join(columns)
                            self.cursor.execute(f"create table {take_table_name} ({column_final})")
                            self.con.commit()
                            self.logger.warning(f"Maintaince id {take_mainid} created a new table {take_table_name}")
                            print("Table created!!")
                        except ValueError:
                            print("Interger only!!")

                else:
                    print("wrong otp")
            else:
                print("wrong crediantles")


bnk = bank()
while True :
    bnk.operation()


