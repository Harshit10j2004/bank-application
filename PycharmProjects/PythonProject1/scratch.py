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


    def operation(self):
        ope = input("What you want to do [Add account,Info of Account,Add balance,Take money,Account close]: ")

        if(ope == 'Add account'):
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
        elif(ope == 'Add balance'):
            try:
                ind = int(input("Enter your account number: "))
                pii = int(input("Enter your pin: "))

                self.cursor.execute("SELECT pin FROM information WHERE account_number = %s", (ind,))
                account_info = self.cursor.fetchone()
                pin = account_info[0]

                if(pii == pin):
                   pay = int(input("Enter the amount "))
                   logging.info(f"user {ind} passes {pay} into the account")

                   self.cursor.execute("update information set balance = balance + %s where account_number = %s",(pay,ind))
                   self.con.commit()

                   self.cursor.execute("select balance from information where account_number = %s",(ind,))
                   new_balance = self.cursor.fetchone()[0]

                   print("Account updated! New balance is:", new_balance)
                   logging.warning(f"user {ind} added more than 5 millon")
                else:
                     print("Pin is incorrect")
            except ValueError:
                print("write only in intergers!!")
            except Exception:
                print("there a error retry!!!")


        elif(ope == 'Take money'):
            try:
              ace = int(input("Input the account number: "))
              pit = int(input("Enter the pin: "))

              self.cursor.execute("select pin from information where account_number = %s",(ace,))
              account_info = self.cursor.fetchone()

              pin = account_info[0]
              if(pit == pin):

                tak = int(input("Enter the amount: "))
                logging.info(f"user {ace} takes {tak} from the account")
                logging.warning(f" user {ace} tries to take more than 2 millon")

                self.cursor.execute("update information set balance = balance - %s where account_number = %s",(tak,ace))
                self.con.commit()

                self.cursor.execute("SELECT balance FROM information WHERE account_number = %s", (ace,))
                new_balance = self.cursor.fetchone()[0]
                print("Amount withdrawn! New balance is:", new_balance)
            except ValueError:
                print("Only intergers")
            except Exception:
                print("there's a error retry!!!")
        elif(ope == 'Account close'):
            try:
                con = input("Are you sure: ")
                if(con == 'yes'):
                  tke = int(input("enter your account number: "))
                  zin = int(input("enter you pin: "))
                  passw = input("enter your password: ")
                  self.cursor.execute("select pin,password from information where account_number = %s", (tke,))

                  account_info = self.cursor.fetchone()
                  pin = account_info[0]
                  password = account_info[1]

                  if(pin == zin and password == passw):
                     con2 = input("this is for last conformation if you want to delete account: ")
                     if(con2 == 'yes'):
                        self.cursor.execute("delete from information where account_number = %s",(tke,))
                        self.con.commit()
                        logging.info(f"the account {tke} is deleted")
                        print(f"your account {tke} is deleted")
                     elif(con2 == 'no'):
                        print(f"your process is stopped account number{tke} is not deleted ")
                  else:
                    print("password or pin is wrong!!!")
                elif(ope == 'no'):
                    print("your process is stopped")
            except ValueError:
                print("enter the right crediantels")

bnk = bank()
while True :
    bnk.operation()


