from datetime import datetime
from config import USER_FILE , THESIS_FILE , REQUEST_FILE
from utils.file_handler import load_data, save_data
from services.defense_service import find_user , freeing_guide_capacity , freeing_thesis_capacity

def request_thesis(username) :
    users = load_data(USER_FILE)
    theses = load_data(THESIS_FILE)
    requests = load_data(REQUEST_FILE)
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

        while True:
            try:
                theses_id = int(input("Enter Thesis ID: "))

                if theses_id < 0:
                    print("Please enter a valid number.")
                    continue

                break

            except ValueError:
                print("Invalid input! Please enter a number.")
        select_thesis = None

        for thesis in theses:
            if thesis["id"] == theses_id:
                select_thesis = thesis
                break

        if select_thesis is None:
            print("ID is not found")
            return

        else:

            if select_thesis["capacity"] <= 0:
                print("capacity of thesis is full. ")
                return

            elif not check_and_reserve_guide_capacity(select_thesis , users) :
                print("capacity of guide professor is full.")
                return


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
                save_data(USER_FILE , users )

def check_and_reserve_guide_capacity(selected_thesis , users) :
    for user in  users : 
        if selected_thesis['professor'] == user['name'] :
            if user['guide_capacity'] > 0 :
                user['guide_capacity'] -=1 
                return True 
            else :
                return False

def resubmit_request_thesis(username):
    requests = load_data(REQUEST_FILE)
    for request in requests : 
        if request['student'] == username and request['status'] == "rejected" :
            print("========== Rejected Requests ==========")
            print(f"Thesis ID : {request["thesis_id"]}")
            print(f"Title     : {request["title"]}")
            print(f"Professor : {request['professor']}")
            print(f"Status    : {request['status']}")
            print(f"Rejected Time : {request['time']}")

            print("-"*45)

            while True:
                try:
                    selected = int(input("Would you like to submit a new thesis request?\n1. Yes \n0. Back\n"))

                    if selected < 0:
                        print("Please enter a valid number.")
                        continue

                    break

                except ValueError:
                    print("Invalid input! Please enter a number.")
            if selected == 0 :
                return
            elif selected == 1 :
                request_thesis(username)
                return
            else : 
                print("invalied number.")
                return

    print("========== Resubmit Thesis Request ==========")
    print("You do not have any rejected thesis requests.")
    return
    

def review_request_thesis(username_input) : 
    requests = load_data(REQUEST_FILE)
    theses = load_data(THESIS_FILE)
    user = find_user(username_input)
    print("\n========== Pending Thesis Requests ==========\n")
    for request in requests:
        if request["professor"] == user["name"] and request["status"] == "pending":
            print(f"Thesis ID : {request['thesis_id']}")
            print(f"Title    : {request['title']}")
            print(f"Student   : {request['student']}")
            print(f"Time      : {request['time']}")
            print("-" * 45)
    print("0.Back")
    while True:
        try:
            choic_thesis = int(input("ID thesis :"))

            if choic_thesis < 0  :
                print("Please enter a valid number.")
                continue

            break
    
        except ValueError:
            print("Invalid input! Please enter a number.")
    if choic_thesis == 0 :
        return
    
    while True:
        try:
            status_thesis = int(input("|Confirmation-> 1  |Reject-> 0 ? "))

            if status_thesis < 0 or status_thesis > 1 :
                print("Please enter a valid number.")
                continue

            break

        except ValueError:
            print("Invalid input! Please enter a number.")
    found = False
    for request in requests:
        if request["thesis_id"] == choic_thesis and request["professor"] == user["name"] and request["status"] == "pending":
            found = True
            if status_thesis == 1:
                request["status"] = "confirmed"
                print("Successfully registered")

            elif status_thesis == 0:
                request["status"] = "rejected"
                print("Successfully registered")
                for thesis in theses : 
                    if thesis["id"] == choic_thesis :
                        thesis["capacity"] += 1
                        freeing_guide_capacity(request)
                        freeing_thesis_capacity(thesis)
                        

    if not found : 
        print("Request not found.")

    save_data(REQUEST_FILE, requests)

def view_thesis_request_status(username):
    requests = load_data(REQUEST_FILE)

    found = False
    counter = 1

    print("========== Thesis Request Status ==========\n")

    for request in requests:
        if request["student"] == username:
            found = True

            print(f"Request #{counter}")
            print("-" * 40)
            print(f"Thesis ID : {request['thesis_id']}")
            print(f"Title     : {request['title']}")
            print(f"Professor : {request['professor']}")
            print(f"Status    : {request['status'].capitalize()}")
            print(f"Time      : {request['time']}")
            print()

            counter += 1

    if not found:
        print("You have not submitted any thesis requests.")