# import random
# from turtle import write_docstringdict
#
#
# def my_function(name, *day):
#     print("hello world " + name + day[1])
#
# my_function("day ","hello","good")
# def new(cars):
#     for x in cars:
#         print(x)
# ford = ["gt","figo"]
# new(ford)
# def second():
#     pass #if anyfunction is free for now so we can write pass statement
# def maxi ( num1, num2,  num3):
#      print(max(num1,num2,num3))
#
# maxi(76,-3,5)
# def liis(x):
#     sum = 0
#     for i in  x:
#         sum = sum + i
#     print(sum)
# liis([1,1,1,1,1])
#
# def muli(x):
#     sum = 1
#     for i in x:
#         sum = sum * i
#     print(sum)
# muli([2,2,3,4,5,6])
#
# def neww(x):
#     sum = 1
#     for i in range (1,x+1):
#        sum =  i*sum
#     print(sum)
# neww(5)
#
# def distel(x):
#     new = []
#     for i in x:
#         if i not in new:
#             new.append(i)
#
#     print(new)
# distel([1,2,3,4,5,5,5,5,6])
#
# def pno(x):
#     sum = 1
#     for i in (2,x):
#         if(x%i == 0):
#             print("prime")
#         else:
#             print("not prime")
# pno(4)
#
# def eve(x):
#     new = []
#     for i in x:
#         if(i%2 == 0):
#             new.append(i)
#     print(new)
#
# eve((1,3,2,4,6,5,86,22,33))
#
# class new:      #class
#     x = 5
#     print(x)
# p = new() #object
# print(p)
#
# class basic:
#     def __init__(self,x):
#         self.x = x
#     def pno(self):
#         sum = 1
#         if(self.x == 2):
#             print("prime")
#         for i in (2, self.x):
#             if (self.x % i == 0):
#                 print("prime")
#             else:
#                 print("not prime")
#
#     def neww(self):
#         sum = 1
#         for i in range(1, self.x + 1):
#             sum = i * sum
#         print(sum)
#
# p1 = basic(5)
# p1.pno()
# p1.neww()
#
# class secnd:
#     def add(self, x,y):
#         print(x+y)
# p2 = secnd()
# p2.add(3,4)
#
# class cir:
#     def __init__(self,r):
#         self.r = r
#
#     def are(self):
#         area = 3.14 * self.r* self.r
#         print(area)
#
#     def par(self):
#         peramet = 2 * 3.14 * self.r
#         print(peramet)
#
# p3 = cir(4)
# p3.are()
# p3.par()
#
# import datetime
# class person:
#     def __init__(self,name,country,dob_year):
#         self.name = name
#         self.country = country
#         self.dob_year = dob_year
#     def info(self):
#         print(self.name)
#         print(self.country)
#     def curage(self):
#
#         age = datetime.datetime.now().year - self.dob_year
#         print(age)
#
# p6 = person('harshit','india',2004)
# p6.info()
# p6.curage()
import csv
import queue
#a, b = (input("enter you name and age: ").split())
#print("name is:",a,"and age is:",b)

#det = (input("Enter the details like (Name,Age,City): ").split())
#print("Name is: ",det[0],";Age is: ,",det[1],";City is: ",det[2])

import random

#class bank:
   # def __init__(self):

     #   self.account = {}

  ##     det = input("Enter the details (Name,Age,City): ").split()
    #    account_no = random.randint(1000000000, 9999999999)
    #     name,age,city = det
    #     self.account[account_no] = {"Name" : name , "Age" : age , "City" : city ,"Account number " : account_no,"Balance" : 0}
    #     print("Your account added sucessfully , Your account number is",account_no)
    #
    #
    # def operation(self):
    #     ope = input("What you want to do [Add account,Info of Account,Add balance,Take money]: ")
    #
    #     if(ope == 'Add account'):
    #         self.detiails()
    #
    #     elif(ope == 'Info of Account'):
    #         inf = int(input("Enter the Account number: "))
    #         print(self.account[inf])
    #
    #     elif(ope == 'Add balance'):
    #         ind = int(input("Enter your account number: "))
    #         pay = int(input("Enter the amount "))
    #
    #         self.account[ind]["Balance"] += pay
    #
    #         print("Account got update balance is now: ",self.account[ind]["Balance"])
    #
    #     elif(ope == 'Take money'):
    #         ace = int(input("Input the account nummber: "))
    #         tak = int(input("Enter the amount: "))
    #
    #
    #         self.account[ace]["Balance"] -= tak
    #
    #         print("Amount is updated ",self.account[ace]["Balance"])
#
# bnk = bank()
# while True :
#     bnk.operation()

# import _mysql_co
# print("yes"

import os
from logging import exception

# file_path = r"C:\Users\harsh\OneDrive\Desktop\new\forpython.txt"
#
# with open(file_path,"r") as file:
#
#
#     content = file.read()
#
# print(content)
#
#
# with open(file_path,"a") as file:
#
#     content = file.write("this is my new day i am doing python and i am doing it in avg way")
#
# with open(file_path,"r") as file:
#
#     content = file.read()
#
# print(content)
#

# import os
#
# fol_path = r"C:\Users\harsh\OneDrive\Desktop"
# file_name = "harshittt"
#
# file_path = os.path.join(fol_path,file_name)
#
# with open(file_path,"w+") as file:
#
#     se = input("Enter the contant: ")
#     contant = file.write(se)
#
# with open(file_path,"r") as file:
#
#     conta = file.read()
# print(conta)

# import os
#
# os.mkdir("test")
# print("it is created")

# print("\102")

# class new:
#
#     def dog(self):
#         print("dog barks")
#
# class sec(new):
#     def cat(self):
#         print("cat meow")
#
# c = sec()
# c.dog()
# c.cat()

# class vechile:
#     def __init__(self,type,model,speed):
#         self.type = type
#         self.model = model
#         self.speed = speed
#
# class bike(vechile):
#     def bke(self):
#         print("type is ",self.type,"model is ",self.model,"speed is ",self.speed)
#
# class car(vechile):
#
#     def cre(self):
#         print("type is ",self.type,"model is ",self.model,"speed is ",self.speed)
#
# c = car("suv","xuv",200)
# b = bike("durt","honda",200)
# c.cre()
# b.bke()
# import os
#
# try:
#     file = open(r"C:\Users\harsh\Desktop\new\forpython.txt","r")
#     con = file.read()
#     print(con)
#
# except FileNotFoundError:
#     print("not found")
#
# finally:
#     if 'file' in locals() and 'file' in globals():
#         file.close()

# a = 5
# b = 8
#
#
# try:
#      print(a/b)
#      k = int(input("enter the value"))
#      print(k)
#
# except ZeroDivisionError:
#     print("this is wrong")
#
# except ValueError:
#     print("only integer")

import os

# filesd = r"C:\Users\harsh\OneDrive\Desktop\new\forpython.txt"
#
# try:
#      file = open(filesd,"r")
#      file.write("heelo")
#      print("done sucessfuly")
#
# except Exception as e:
#     print("there is a error, the error is :",e)
#
# finally:
#     if 'file' in locals() and 'file' in globals():
#         file.close
#
# class InsufficientbalanceError(Exception):
#     pass
# try:
#
#     a = int(input("enter the balance: "))
#     b = int(input("Enter the amount: "))
#
#     if a<b:
#         raise InsufficientbalanceError("Insufficient balance")
#
#     else:
#         a = a-b
#         print("now balance is :",a)
#
# except ValueError:
#     print("enter the interger value please")
# except InsufficientbalanceError as e:
#     print(e)

# class outofrangeError(Exception):
#
#     pass
#
# try:
#     mylist = ["hello","i","am","harshit"]
#     f = int(input("enter the len: "))
#
#     if(len(mylist)<f):
#         raise outofrangeError("out of range")
#     for i in range (f):
#         print(mylist[i])
# except outofrangeError as e:
#     print(e)
# except ValueError:
#     print("insert in interger")

# import logging
#
# logging.basicConfig(
#     filename = "app.txt",
#     level = logging.DEBUG,
#     format = "%(asctime)s - %(levelname)s - %(message)s",
#     datefmt= "%Y-%m-%d  %H-%M-%S "
#  )
#
# a = int(input("Enter the account: "))
# b = input("enter the password: ")
# c = 'harshit'
# if(c == b):
#     print("entered sucessfully")
#     logging.warning(f"user {a} is entered")
# else:
#     print("wrong credientials")
#     logging.warning(f"wrong credientials from {a}")
#
# import threading
# import time
# from time import sleep
#
#
# class sol:
#     def hello(self):
#         for i in range(34):
#             print("hello")
#             time.sleep(1)
#
#     def hii(self):
#         for i in range(34):
#             print("hii")
#             time.sleep(1)
# t = sol()
# t1 = threading.Thread(target = t.hello)
# t2 = threading.Thread(target = t.hii)
#
# t1.start()
# t1.join(1)
# t2.start()
# print(t1.name)
# t1.name = "harsh"
# print(t1.name)
# t2.join(1)

# import threading
# from platform import release
# from time import sleep
#
# lock1 = threading.Lock()
# lock2 = threading.Lock()
# lock3 = threading.Lock()
# class First:
#     lock2.acquire()
#     lock3.acquire()
#     def even(self):
#             for i in range(1,27):
#              lock1.acquire()
#              print("its even")
#
#              sleep(1)
#              lock2.release()
#     def odd(self):
#         for i in range (65,91):
#                lock2.acquire()
#                print(chr(i)," ")
#
#                sleep(1)
#
#                lock3.release()
#
#     def new(self):
#          for i in range(27):
#              lock3.acquire()
#              print("message:")
#              lock1.release()
#              sleep(1)
#
# t = First()
#
#
# t1 = threading.Thread(target=t.even)
# t2 = threading.Thread(target=t.odd )
# t3 = threading.Thread(target=t.new)
#
# t1.start()
# t2.start()
# t3.start()
#

# import threading
# from time import sleep
# from queue import Queue
#
# class New:
#     q = Queue()
#     lock1 = threading.Lock()
#     lock2 = threading.Lock()
#
#     def __init__(self):
#         self.q = Queue()
#         self.lock1 = threading.Lock()
#         self.lock2 = threading.Lock()
#         self.n = int(input("enter the number: "))
#         self.lock2.acquire()
#
#
#     def item(self):
#         for i in range (1,self.n+1):
#             self.lock1.acquire()
#             self.q.put(i)
#             print("number go to queue: ",i)
#             sleep(2)
#             self.lock2.release()
#
#     def sqr(self):
#         for i in range (1,self.n+1):
#             self.lock2.acquire()
#
#             sum = self.q.get()
#             result = sum*sum
#             print("the squre is: ",result)
#             sleep(0.1)
#             self.lock1.release()
#
# t = New()
#
# t1 = threading.Thread(target= t.item,args=() )
# t2 = threading.Thread(target= t.sqr,args=())
#
# t1.start()
# t2.start()
#
#
#
# t1.join()
# t2.join()
#
# print("execution complete")

import os
from os.path import exists

# os.mkdir(r"C:\Users\harsh\newdict123")
# print("created")

# os.rmdir(r"C:\Users\harsh\newdict123")
# print("removed")

# os.mkdir(r"C:\Users\harsh\forlog2")
# print("created")
#
# file_path = r"C:\Users\harsh\forlog2"

# print("file created")
#
# with open("logs2.txt","r+") as file:
#     file.write("this is a log file ")
#     print(file.read())

# import os
# import shutil
#
# directory_path = r"C:\Users\harsh\newdir"
# os.makedirs(directory_path,exist_ok= True)
# file_path = os.path.join(directory_path,"file_name.txt")
#
# with open(file_path,"a") as file:
#     file.write("hello i am harshit")
# with open(file_path,"r") as file:
#     print(file.read())
# file_path = os.path.join(directory_path,"againnew.txt")
# with open(file_path,"a") as file:
#     file.write("hello there")
# print(os.listdir(directory_path))

# os.rmdir(directory_path)
# print(os.listdir(directory_path))
# print("removed")

# shutil.rmtree(directory_path)
# print("removed")

# import os
# import shutil
#
# dire_path = r"C:\Users\harsh\newdir"
# os.makedirs(dire_path, exist_ok= True)
# file_path = os.path.join(dire_path,"harshit.txt")
# with open(file_path,"a") as file:
#     file.write("hello")
#
# os.chmod(file_path,0o744)
#
# print("permission changed")
#
# shutil.rmtree(dire_path)

# import mysql.connector
# dotenv_path= r'C:\Users\harsh\database.env'
# import os
#
# from dotenv import load_dotenv, find_dotenv
#
# env_file = find_dotenv()
# print(f"Found .env file at: {env_file}")
#
# load_dotenv(r"C:\Users\harsh\harshit\database.env")
#
# os.environ['my_var'] = "hello"
# DB_host = os.getenv('DB_host')
# db_user = os.getenv('DB_user')
# db_password = os.getenv('DB_password')
# db_database = os.getenv('DB_database')
#
# print("env: ",os.getenv('my_var'))
# print(f"db host {DB_host}")
#
# print(f"db password {db_password}")


# import os
#
# print("hello")
# print(os.getpid())

# import os
#
# os.system("dir")

 # import subprocess
#
# ans = subprocess.run(['cmd','/c','dir'],capture_output = True, text=True)
#
# print(ans.stdout)

# import subprocess
#
# ans = subprocess.Popen(["python","--help"],stdout=subprocess.PIPE,stderr = subprocess.PIPE, text=True)
#
# stdout ,stderr = ans.communicate()
# print("Stderr",stderr)
# print("stdout",stdout)

import subprocess

# app.py

# from fastapi import FastAPI
#
# print("connection")

# import json
#
#
# track = "new.json"
#
# data = []
#
# for i in range (50):
#
#     data.append({"id" :i})
#
# with open(track,"w") as file:
#
#     json.dump(data,file,indent=4)
#
# with open(track,"r") as file:
#
#     print(json.load(file))


# import time
# import sys
#
# def loading_animation():
#     loading_text = "Loading"
#     for _ in range(5):  # Number of loading iterations
#         for symbol in ['.', '..', '...']:
#             sys.stdout.write(f'\r{loading_text}{symbol}')
#             sys.stdout.flush()  # Force the output to be printed
#             time.sleep(0.5)  # Adjust time for longer/shorter delay
#
#     print("\nDone!")
#
# # Call the function
# loading_animation()

# import mysql.connector  # import
# import csv
# import zipfile
# class basic:
#
#
#     def __init__(self,db_name):  # connectiom
#
#      self.con = mysql.connector.connect(
#
#         host = "localhost",
#         user = "root",
#         password = "Harshit@1234",
#         database = db_name   # db we want
#     )
#
#      self.cursor = self.con.cursor()
#
#
#     def ope(self):
#
#             for_zip = [] # for saving the for making it zip
#             self.cursor.execute(f"Show tables")
#             tables = [table[0] for table in self.cursor.fetchall()]
#
#             for table_name in tables:
#
#                 file_name = f"{table_name}_backup.csv"
#
#                 self.cursor.execute(f"Select * from {table_name}")
#
#                 ans = self.cursor.fetchall()
#
#                 columns_name = [desc[0] for desc in self.cursor.description]
#
#                 with open (file_name ,"w") as file:
#
#                     writer = csv.writer(file)
#
#                     writer.writerow(columns_name)
#
#                     writer.writerows(ans)
#
#                 for_zip.append(file) # appending the files for making it zip
#
#                 backup = input("Enter the backfile zip name !!! warning you can only create one time so amke it more meaningful: ")
#
#                 with zipfile.ZipFile(backup,"w") as zipf:
#
#                     for zip1 in for_zip:
#
#
#                         zipf.write(zip1)
#
#                         print("zipped sucessfully!!")
#
#
#
# db_sel = input("enter the db: ")
# b1 = basic(db_sel)
#
#
# b1.ope()

# class bank:
#     def __init__(self):
#         self.logged_in = False
#
#     def login(self):
#         # Your login logic here
#         username = input("Enter username: ")
#         password = input("Enter password: ")
#         if username == "admin" and password == "123":  # dummy example
#             print("Login successful!")
#             self.logged_in = True
#         else:
#             print("Invalid credentials.")
#
#     def logout(self):
#         print("Logging out...")
#         self.logged_in = False
#
#     def operation(self):
#         if not self.logged_in:
#             self.login()
#             if not self.logged_in:
#                 return  # Exit if login fails
#
#         while self.logged_in:
#             print("\n--- Menu ---")
#             print("1. View Balance")
#             print("2. Deposit Money")
#             print("3. Withdraw Money")
#             print("4. Logout")
#             choice = input("Enter your choice: ")
#
#             if choice == '1':
#                 print("Viewing balance...")
#             elif choice == '2':
#                 print("Depositing money...")
#             elif choice == '3':
#                 print("Withdrawing money...")
#             elif choice == '4':
#                 self.logout()
#             else:
#                 print("Invalid choice.")
#
# # Main code
# bnk = bank()
# while True:
#     bnk.operation()


# import mysql.connector
#
#
# class Main:
#
#     def __init__(self):
#
#         conn = mysql.connector.connect(
#             host = "host.docker.internal",
#             user = "root",
#             password = "Harshit@1234",
#             database = "python"
#         )
#
#         self.cursor = self.conn.cursor()
#         print("connection set")
#
#     def ope(self):
#
#         self.cursor.execute("select * from hello")
#         o = self.cursor.fetchall()
#         print(o)
#
# ma = Main()
# while True:
#     ma.ope()


# import mysql.connector
# from mysql.connector import Error
#
# def create_connection():
#     try:
#         conn = mysql.connector.connect(
#             host='localhost',      # Name of the MySQL container (use 'localhost' if not using Docker)
#             user='root',
#
#             password='Harshit@1234',
#             database='python'
#         )
#         if conn.is_connected():
#             print("✅ Connected to MySQL")
#             return conn
#     except Error as e:
#         print(f"❌ Error: {e}")
#         return None
#
# def create_table(conn):
#     try:
#         cursor = conn.cursor()
#         cursor.execute("""
#             CREATE TABLE IF NOT EXISTS users (
#                 id INT AUTO_INCREMENT PRIMARY KEY,
#                 name VARCHAR(100),
#                 age INT
#             )
#         """)
#         conn.commit()
#     except Error as e:
#         print(f"❌ Table creation error: {e}")
#
# def insert_user(conn, name, age):
#     try:
#         cursor = conn.cursor()
#         cursor.execute("INSERT INTO users (name, age) VALUES (%s, %s)", (name, age))
#         conn.commit()
#         print("✅ User added.")
#     except Error as e:
#         print(f"❌ Insert error: {e}")
#
# def display_users(conn):
#     try:
#         cursor = conn.cursor()
#         cursor.execute("SELECT * FROM users")
#         rows = cursor.fetchall()
#         print("\n📄 Users in DB:")
#         for row in rows:
#             print(row)
#     except Error as e:
#         print(f"❌ Fetch error: {e}")
#
# if __name__ == "__main__":
#     conn = create_connection()
#     if conn:
#         create_table(conn)
#         while True:
#             print("\n1. Add User\n2. Show Users\n3. Exit")
#             choice = input("Enter choice: ")
#             if choice == "1":
#                 name = input("Enter name: ")
#                 age = int(input("Enter age: "))
#                 insert_user(conn, name, age)
#             elif choice == "2":
#                 display_users(conn)
#             elif choice == "3":
#                 conn.close()
#                 print("🔌 Connection closed.")
#                 break
#             else:
#                 print("❌ Invalid choice.")

# import requests
# import mysql.connector
# import random
# from dotenv import load_dotenv
# import os
# import logging
#
# log_path = os.getenv("LOG_PATH", "logs/logs.txt")
# log_dir = os.path.dirname(log_path)
#
# if not os.path.exists(log_dir):
#     os.makedirs(log_dir, exist_ok=True)
#
# logging.basicConfig(
#     level= logging.DEBUG,
#     format='%(asctime)s - %(levelname)s - %(message)s',
#     filename = log_path,
#     filemode='a'
# )
#
# load_dotenv(os.getenv("DOTENV_PATH", "healthcheck.env"))
#
#
#
#
# class Dashborad:
#
#     def __init__(self):
#         self.con = mysql.connector.connect(
#             host=os.getenv("db_host"),
#             user=os.getenv("db_user"),
#             password=os.getenv("db_password"),
#             database=os.getenv("db_database")
#         )
#
#         self.cursor = self.con.cursor()
#
#     def adduser(self):
#
#         try:
#
#             print("Welcome to healthcheck for signup fill details")
#
#             id = random.randint(1000,9999)
#             name = input("Enter your name: ")
#             email = input("Enter your email: ")
#
#
#
#             mail_response = requests.post("http://emailapi:8000/signup_mail",data={"email": email})
#
#             if mail_response.status_code != 200:
#                 print("Failed to send OTP:", mail_response.json())
#                 logging.error("During signup dashboard is not getting response from signup email api")
#                 return
#
#             print("OTP sent to your email.")
#
#
#
#             otp_sent = mail_response.json().get("otp")
#
#             getotp = int(input("enter the otp: "))
#
#
#
#             if(otp_sent == getotp):
#
#
#
#                 url = input("Enter the url: ")
#
#                 payload = {
#                     "id": id,
#                     "name": name,
#                     "email": email,
#                     "url": url
#                 }
#
#                 final_response = requests.post("http://loginandsignupapi:8001/signup", data=payload)
#                 if final_response.status_code == 200:
#                     print("response", final_response.json().get("response"))
#                 else:
#                     print("Failed to save user:", final_response.json())
#                     logging.error("During signup dashboard is not getting response from signupapi")
#
#         except Exception as e:
#
#             logging.error(f"Error occur during signup {e}")
#
#             print(e)
#
#
#
#     def login(self):
#
#         try:
#
#
#                 print("Welcome to healthcheck ")
#
#
#                 email = input("Enter your email: ")
#
#                 self.cursor.execute(f"select email from user where email = %s",(email,))
#                 isitavi = self.cursor.fetchone()
#
#                 if isitavi is not None:
#
#
#                     mail_response = requests.post("http://emailapi:8000/login_mail", data={"email": email})
#
#                     if mail_response.status_code != 200:
#                         print("Failed to send OTP:", mail_response.json())
#                         logging.error("During login dashboard is not getting response from login email api")
#                         return
#
#                     print("OTP sent to your email.")
#
#                     response_json = mail_response.json()
#
#
#                     otp_sent = int(response_json.get("otp"))
#
#                     getotp = int(input("enter the otp: "))
#
#                     if (otp_sent == getotp):
#                         payload = {
#
#                                 "email": email
#                             }
#
#                         final_response = requests.post("http://loginandsignupapi:8001/login", data=payload)
#                         if final_response.status_code == 200:
#                             print(final_response.json())
#                         else:
#                             logging.error("During login dashboard is not getting response from login api")
#                             print("Login failed")
#
#                     else:
#                         print("wrong otp")
#
#                 else:
#                     print("user not found")
#                     logging.info("unregistered user tried to enter!")
#
#
#         except Exception as e:
#             logging.error(f"Error occur in dashboard during login {e}")
#             print(e)
#
# d = Dashborad()
# while True:
#
#     ope = input("Login/Signup/Exit: ")
#
#     if ope == 'Login':
#         d.login()
#
#     elif ope == 'Signup':
#
#         d.adduser()
#
#     elif ope == 'Exit':
#         break


