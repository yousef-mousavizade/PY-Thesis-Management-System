from datetime import datetime
from config import USER_FILE , THESIS_FILE , REQUEST_FILE
from utils.file_handler import load_data, save_data
from defense_service import find_user

users = load_data(USER_FILE)
theses = load_data(THESIS_FILE)
requests = load_data(REQUEST_FILE)

def request_thesis(username) :
    Duplicate_request = False
    for request in requests : 
        if request["student"] == username and request['status'] == "pending" :
            print ("You already have an active thesis request.")
            Duplicate_request = True
            break
    if not Duplicate_request :
        print("\n========== Available Thesis Topics ==========\n")

        for thesis in theses:
            print(f"ID         : {thesis['id']}")
            print(f"Title      : {thesis['title']}")
            print(f"Professor  : {thesis['professor']}")
            print(f"Capacity   : {thesis['capacity']}")
            print("-" * 50)

        theses_id = int(input("Enter Thesis ID: "))

        select_thesis = None

        for thesis in theses:
            if thesis["id"] == theses_id:
                select_thesis = thesis
                break

        if select_thesis is None:
            print("ID is not found")

        else:

            if select_thesis["capacity"] <= 0:
                print("capacity is full ")

            else:

                print(f"Title {select_thesis['title']},successfully forrwarded")

                now = datetime.now()
                time_str = now.strftime("%Y/%m/%d  %H:%M")

                Request_thesis = {
                    "student": username,
                    "thesis_id": theses_id,
                    "title": select_thesis["title"],
                    "status": "pending",
                    "professor": select_thesis["professor"],
                    "time": time_str

                }

                requests.append(Request_thesis)
                save_data(REQUEST_FILE, requests)

                select_thesis["capacity"] -= 1
                save_data(THESIS_FILE, theses)

def resumbit_request_thesis(username):
    for request in requests : 
        if request['student'] == username and request['status'] == "rejected" :
            print("========== Rejected Requests ==========")
            print(f"Thesis ID : {request["thesis_id"]}")
            print(f"Title     : {request["title"]}")
            print(f"Professor : {request['professor']}")
            print(f"Status    : {request['status']}")
            print(f"Rejected Time : {request['time']}")

            print("-"*45)
            selected = int(input("Would you like to submit a new thesis request?"))
            print("1. Yes \n0. Back")
            if selected == 0 :
                break
            elif selected == 1 :
                request_thesis(username)
        else :
            print("========== Resubmit Thesis Request ==========")
            print("You do not have any rejected thesis requests.")
            break
def reviow_request_thesis(username_input) : 
    user = find_user(username_input)
    print("\n========== Pending Thesis Requests ==========\n")
    for request in requests:
        if request["professor"] == user["name"] and request["status"] == "pending":
            print(f"Thesis ID : {request['thesis_id']}")
            print(f"Tiltle    : {request['title']}")
            print(f"Student   : {request['student']}")
            print(f"Time      : {request['time']}")
            print("-" * 45)
    while True:
        try:
            choic_thesis = int(input("ID thesis :"))

            if choic_thesis < 0  :
                print("Please enter a valid number.")
                continue

            break

        except ValueError:
            print("Invalid input! Please enter a number.")

    while True:
        try:
            status_thesis = int(input("|Confirmation-> 1  |Reject-> 0 ? "))

            if choic_thesis < 0 or choic_thesis > 1 :
                print("Please enter a valid number.")
                continue

            break

        except ValueError:
            print("Invalid input! Please enter a number.")

    for request in requests:
        if request["thesis_id"] == choic_thesis:
            while True : 
                if status_thesis == 1:
                    request["status"] = "confirmed"
                    print("Successfully registered")
                    break

                elif status_thesis == 0:
                    request["status"] = "rejected"
                    print("Successfully registered")
                    for thesis in theses : 
                        if thesis["id"] == choic_thesis :
                            thesis["capacity"] += 1
                    break 

    save_data(REQUEST_FILE, requests)
