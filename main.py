import time
from config import USER_FILE , THESIS_FILE , REQUEST_FILE
from utils.file_handler import load_data, save_data
from services.thesis_service import request_thesis , resubmit_request_thesis , review_request_thesis , view_thesis_request_status 
from services.defense_service import submit_defense_request , review_defense_request , register_defense_grade
from services.defense_service import  search_in_theses_bank
def loading_search():
    print("Searching", end="", flush=True)
    for _ in range(3):
        time.sleep(0.5)
        print(".", end="", flush=True)
    print("\n")
users = load_data(USER_FILE)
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
                    print("      ==MENU==    ")
                    print("1.Request for thesis course")
                    print("2.View thesis course status")
                    print("3.Resubmitting the request for taking the thesis course")
                    print("4.Submit a defense request")
                    print("5.Search in the theses bank")

                    print("0.Exit")
                    while True:
                        try:
                            chosen = int(input("choose:"))

                            if chosen < 0:
                                print("Please enter a valid number.")
                                continue

                            break

                        except ValueError:
                            print("Invalid input! Please enter a number.")

                    if chosen == 0:
                        break

                    elif chosen == 1:

                        request_thesis(username_input)

                    elif chosen == 2:

                        view_thesis_request_status(username_input)

                    elif chosen == 3:
                        
                        resubmit_request_thesis(username_input)

                    elif chosen == 4 :
                        submit_defense_request(username_input)

                    elif chosen == 5 : 
                        search_box = input("Enter title, keyword, author or abstract: ").strip().lower()
                        loading_search()
                        search_in_theses_bank(search_box)
                    else :
                        print("invalied number! , try again...")
                        continue
                        
                elif user["status"] == "professor":

                    print("      ==MENO==    ")
                    print("1.Review of Thesis Requests")
                    print("2.Review Defense Requests")
                    print("3.Register Defense Grade")
                    print("4.Search in the theses bank")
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

                        review_request_thesis(username_input)

                    elif choice == 2 :
                        review_defense_request(username_input)
                        
                    elif choice == 3 :
                        register_defense_grade(username_input)

                    elif choice == 4 : 
                        search_box = input("Enter title, keyword, author or abstract: ").strip().lower()

                        loading_search()
                        search_in_theses_bank(search_box)
                    else :
                        print("invalied number! , try again...")
                        continue

            login_success = True
            break

    if not login_success:
        print("Username or password is incorrect ")