import json
from datetime import datetime
from config import USER_FILE , THESIS_FILE , REQUEST_FILE
from utils.file_handler import load_data, save_data
from services.thesis_service import request_thesis , resumbit_request_thesis , reviow_request_thesis
from services.defense_service import submit_defense_request , review_defense_request , register_defense_grade
from services.defense_service import grade_status
users = load_data(USER_FILE)
theses = load_data(THESIS_FILE)
requests = load_data(REQUEST_FILE)
while True :
    print ("\n    ~LOGIN MENO~   ")
    username_input = input(" #Enter username: ")
    password_input = input(" #Enter password: ")

    login_success = False
 
    for user in users:
        if user["username"] == username_input and user["password"] == password_input :
            print("Login successful")
            print("Welcome", user["name"])

            while True:

                if user["status"] == "student":
                    print("      ==MENO==    ")
                    print("1.Request for thesis course")
                    print("2.View thesis course status")
                    print("3.Resubmitting the request for taking the thesis course")
                    print("4.Submit a defense request")
                    print("5.Search in the dissertation bank")
                    print("0.Exit")

                    choose = int(input("choose:"))

                    if choose == 0:
                        break
                    elif choose == 1:
                        request_thesis(username_input)
                    elif choose == 2:

                        thesis_requests = load_data(REQUEST_FILE)
                        for request in thesis_requests:
                            if request["student"] == username_input:
                                print(request)
                    elif choose == 3:
                        resumbit_request_thesis(username_input)
                    elif choose == 4 :
                        submit_defense_request(username_input)

                    else :
                        print("invalied number! , try again...")
                        continue
                        
                if user["status"] == "ostad":

                    print("      ==MENO==    ")
                    print("1.Review of Thesis Requests")
                    print("2.Review Defense Requests")
                    print("3.Register Defense Grade")
                    print("0.Exit")

                    while True:
                        try:
                            choice = int(input("choose :"))

                            if choice < 0:
                                print("Please enter a valid number.")
                                continue

                            break

                        except ValueError:
                            print("Invalid input! Please enter a number.")
                    if choice == 0:
                        break

                    elif choice == 1:

                        print("\n========== Pending Thesis Requests ==========\n")
                        for request in requests:
                            if request["professor"] == user["name"] and request["status"] == "pending":
                                print(f"Thesis ID : {request['thesis_id']}")
                                print(f"Tiltle    : {request['title']}")
                                print(f"Student   : {request['student']}")
                                print(f"Time      : {request['time']}")
                                print("-" * 45)

                        reviow_request_thesis(username_input)

                    elif choice == 2 :
                        review_defense_request(username_input)
                        
                    elif choice == 3 :
                        register_defense_grade(username_input)
                        pass
                    else :
                        print("invalied number! , try again...")
                        continue

            login_success = True
            break

    if not login_success:
        print("Username or password is incorrect ")