import json
from datetime import datetime
from config import USER_FILE , THESIS_FILE , REQUEST_FILE , DEFENS_REQUEST_FILE ,THESIS_BANK_FILE
from utils.file_handler import load_data, save_data

def get_keywords(number) :
    Words = []
    for i in range(1 , number + 1) :
        new_word = input(f"key word{i} : ")
        Words.append(new_word)
    return Words


def submit_defense_request(username) : 
     defense_request = load_data(DEFENS_REQUEST_FILE)
     requests = load_data(REQUEST_FILE)
     for request in requests : 
        if request['student'] ==username and request['status'] == "confirmed" :
            request_time = datetime.now()
            time_str = request_time.strftime("%Y/%m/%d  %H:%M")
            time_req = datetime.strptime(request["time"], "%Y/%m/%d  %H:%M")
            now = datetime.now()
            dif_time = (now - time_req).days 
            if request['status'] == "confirmed" and dif_time >=90 :
                for defense in defense_request:
                    if defense["student"] == username:
                        print("You have already submitted a defense request.")
                        return
                print("======== Defense Request ========")
                title_defens   = input ("Title     :")
                abstract_defens= input ("Abstract  :")
                print ("~Keywords~ ")
                while True:
                    try:
                        key_number = int(input("How many do you have keyword ?"))

                        if key_number < 0:
                            print("Please enter a valid number.")
                            continue

                        break

                    except ValueError:
                        print("Invalid input! Please enter a number.")
                keyword_defens = get_keywords(key_number)
                pdf_defens     = input ("PDF File  :(Adress)")
                fpage_defens   = input ("First Page:(Adress)")
                lpage_defens   = input ("Last Page :(Adress)")
                while True:
                    ready = input("Ready for defense? (y/n): ").lower()

                    if ready == "y":
                        ready = True
                        break

                    elif ready == "n":
                        ready = False
                        break

                    else:
                        print("Please enter y or n.")
                defense_request_data = {
                        "student": find_user(request['student'])['name'] ,
                        "thesis_id": request["thesis_id"],
                        "title": request["title"],
                        "professor": request["professor"],

                        "abstract": abstract_defens,

                        "keywords": keyword_defens, 

                        "pdf_file": pdf_defens,

                        "first_page": fpage_defens,

                        "last_page": lpage_defens,

                        "ready":ready ,

                        "status": "pending",

                        "request_time": time_str,

                        "defense_date": "",

                        "internal_reviewer": "",

                        "external_reviewer": "",

                        "guide_grade": None,

                        "internal_grade": None,

                        "external_grade": None,

                        "final_grade": None,

                        "result": ""
                    }
                defense_request.append(defense_request_data)
                save_data(DEFENS_REQUEST_FILE , defense_request)
                print("Defense request submitted successfully.")
                return
            print("Not yet")
        else :
            print("You are not eligible to submit a defense request.")
            return
            
def find_user(username) : 
    users = load_data(USER_FILE)
    for user in users : 
        if user['username'] == username :
            return user

def show_pending_defense_requests(professor): 
    defense_request = load_data(DEFENS_REQUEST_FILE)
    for request in defense_request : 
        if request['status'] == "pending" and request['professor'] == professor :
            print(f"Thesis ID    : {request['thesis_id']}")
            print(f"Student      : {request['student']}")
            print(f"Title        : {request['title']}")
            print(f"Request Date : {request['request_time']}")
            print(f"Ready        : {request['ready']}")
            print("-" * 55)

def find_request(thesisid, name_professor ,  defense_request):
    for request in defense_request : 
        if request['thesis_id'] == thesisid and request["professor"] == name_professor:
            return request
            
def show_defense_details(request):
    print("\n")
    print("=" * 55)
    print("          DEFENSE REQUEST DETAILS")
    print("=" * 55)

    print(f"Student              : {request['student']}")
    print(f"Thesis ID            : {request['thesis_id']}")
    print(f"Title                : {request['title']}")
    print(f"Professor            : {request['professor']}")
    print(f"Abstract             : {request['abstract']}")
    print(f"Keywords             : {', '.join(request['keywords'])}")
    print(f"PDF File             : {request['pdf_file']}")
    print(f"First Page Image     : {request['first_page']}")
    print(f"Last Page Image      : {request['last_page']}")
    print(f"Request Time         : {request['request_time']}")
    print(f"Ready For Defense    : {request['ready']}")

def list_internal_reviewers () : 
    users = load_data(USER_FILE)
    count = 1
    for user in users : 
        if user['status'] == "professor" and user['reviewer_capacity'] > 0 :
            print(f"{count}.{user['name']}")
            count += 1 
    print("-"*55)

def defense_scheduling(request) : 
    users = load_data(USER_FILE)
    print("\n")
    print("=" * 55)
    print("          DEFENSE SCHEDULING")
    print("=" * 55)

    print("Enter the following information:\n")

    while True:
        defense_date = input("Defense Date (YYYY/MM/DD): ")

        try:
            defense_date = datetime.strptime(defense_date, "%Y/%m/%d")
            break

        except ValueError:
            print("Invalid date format. Please use YYYY/MM/DD.")
    print (" ~Internal Reviewers~ ")
    list_internal_reviewers()
    while True :
        found = False
        name_internal_reviewer = input("Enter internal reviewe name :")
        for user in users :
            if user['name'] == name_internal_reviewer :
                found = True
                user['reviewer_capacity'] -= 1
                save_data(USER_FILE , users)
                break
        if found :
            break
        else :
            print("reviewer not found , pleas try again ")
            continue
    name_ext_reviewer = input("Enter External Reviewer :")
    print("=" * 55)
    request['defense_date'] = defense_date.strftime("%Y/%m/%d")
    request['internal_reviewer'] = name_internal_reviewer
    request['external_reviewer'] = name_ext_reviewer
    return 

def review_defense_request(username) : 
    defense_request = load_data(DEFENS_REQUEST_FILE)
    print("========== Defense Requests ==========")
    name_professor = find_user(username)['name']
    show_pending_defense_requests(name_professor)
    print("0. Back")
    print("=" * 55) 
    while True:
        try:
            thesis_id = int(input("Enter Thesis ID :"))

            if thesis_id < 0:
                print("Please enter a valid number.")
                continue

            break

        except ValueError:
            print("Invalid input! Please enter a number.")
    if thesis_id == 0 : 
        return 
    request_selected = find_request(thesis_id ,name_professor,  defense_request)
    if request_selected is None:
        print("Defense request not found.")
        return
    show_defense_details(request_selected)
    print("=" * 55)
    print("1. Approve Defense Request")
    print("2. Reject Defense Request")
    print("0. Back")
    print("=" * 55) 
    while True:
        try:
            choice = int(input("Enter Qualification?"))

            if choice < 0:
                print("Please enter a valid number.")
                continue

            break

        except ValueError:
            print("Invalid input! Please enter a number.")

    if choice == 0 :
        return 
    
    elif choice == 1 :
        request_selected['status'] = "approved"
        defense_scheduling(request_selected)
        print("Defense request approved successfully.")
    elif choice == 2 :
        request_selected['status'] = "rejected"
        print(f"Defense request on {request_selected['title']} was rejected ")
    else :
        print("invalid choice.")
        return
    save_data(DEFENS_REQUEST_FILE, defense_request)

def available_defenses (professor , defense_request) : 

    for request in defense_request :
        if request['status'] == 'approved' :
            if request['professor'] ==professor['name'] or request['internal_reviewer'] == professor['name'] :
                print(f"Thesis ID       : {request['thesis_id']}")
                print(f"Student         : {request['student']}")
                print(f"Title           : {request['title']}")
                print(f"Professor       : {request['professor']}")
                print(f"Guide Grade     : {request['guide_grade']}")
                print(f"Internal Grade  : {request['internal_grade']}")
                print(f"External Grade  : {request['external_grade']}")
                print("-" * 60)

def return_request_selected(thesis_id ,name_professor ,  defense_request) :
    for request in defense_request : 
        if thesis_id == request['thesis_id'] and request["professor"] == name_professor: 
            return request
        
def register_guide_grades(request):
    print("\n")
    print("=" * 60)
    print("          GUIDE PROFESSOR PANEL")
    print("=" * 60)

    print(f"Student             : {request['student']}")
    print(f"Thesis ID           : {request['thesis_id']}")
    print(f"Title               : {request['title']}")
    print(f"Defense Date        : {request['defense_date']}")
    print(f"Internal Reviewer   : {request['internal_reviewer']}")
    print(f"External Reviewer   : {request['external_reviewer']}")
    print("-" * 60)

    while True:
        try:
            guid_grade = float(input("Register Guide Grade            (0-20): "))

            if guid_grade < 0 or guid_grade > 20 :
                print("Please enter a valid number.")
                continue

            break

        except ValueError:
            print("Invalid input! Please enter a number.")

    while True:
        try:
            external_grade = float(input("Register External Reviewer Grade (0-20):"))



            if external_grade < 0 or external_grade > 20 :
                print("Please enter a valid number.")
                continue

            break

        except ValueError:
            print("Invalid input! Please enter a number.")

    request['guide_grade'] = guid_grade
    request['external_grade'] = external_grade
    print("Registered successfully.")

def register_internal_reviewer_grade(request):
    print("\n")
    print("=" * 60)
    print("         INTERNAL REVIEWER PANEL")
    print("=" * 60)

    print(f"Student             : {request['student']}")
    print(f"Thesis ID           : {request['thesis_id']}")
    print(f"Title               : {request['title']}")
    print(f"Defense Date        : {request['defense_date']}")
    print(f"Guide Professor     : {request['professor']}")
    print("-" * 60)

    while True:
        try:
            internal_grade = float(input( ("1. Register Internal Reviewer Grade (0-20): ")))


            if internal_grade < 0 or internal_grade > 20 :
                print("Please enter a valid number.")
                continue

            break

        except ValueError:
            print("Invalid input! Please enter a number.")
    request['internal_grade'] = internal_grade
    print("Registered successfully.")

def register_defense_grade(username) :
    defense_requests = load_data(DEFENS_REQUEST_FILE)
    professor = find_user(username)
    
    print("\n")
    print("=" * 55)
    print("            DEFENSE REQUESTS")
    print("=" * 55)

    print("Available Defenses\n")

    available_defenses (professor,defense_requests)
    
    print("0. Back")
    print("-" * 55)

    while True:
        try:
            thesis_id = int(input("Enter Thesis ID :"))
            request_selected = return_request_selected(thesis_id,professor['name'],defense_requests)
            if request_selected is None:
                print("Defense request not found.")
                return
            if thesis_id < 0:
                print("Please enter a valid number.")
                continue

            break

        except ValueError:
            print("Invalid input! Please enter a number.")

    if request_selected['professor'] == professor['name'] : #guid professor

        if request_selected["guide_grade"] is not None:
            print("Guide grade has already been registered.")
            return

        register_guide_grades(request_selected)

    elif request_selected['internal_reviewer'] == professor['name'] : #internal reviewer

        if request_selected["internal_reviewer"] is not None:
            print("Internal grade has already been registered.")
            return
         
        register_internal_reviewer_grade(request_selected)

    else :
        print("Invalid input! Please enter valied number.")
    
    finalize_defense(request_selected , defense_requests )
    if not grade_status(request_selected):
        save_data(DEFENS_REQUEST_FILE, defense_requests)

def grade_status (request) : 
    if (request['external_grade'] is not None
    and request['guide_grade'] is not None
    and request['internal_grade'] is not None) :
        return True
    else :
        return False

def calculation_final_grade (request) : 
    avg_grade = (request['external_grade'] + request['guide_grade'] + request['internal_grade']) / 3 

    return round(avg_grade , 2 )

def defense_result (final_grade) : 

    PASS = "Defense"
    FAIL = "Defense Again"
    return PASS if final_grade >= 10 else FAIL 

def add_to_thesis_bank(request) : 
    thesis_bank = load_data(THESIS_BANK_FILE)
    thesis = {
    "title": request["title"],
    "abstract": request["abstract"],
    "keywords": request["keywords"],
    "author": request["student"],
    "professor": request["professor"],
    "year": datetime.now().year,
    "defense_date": request["defense_date"],
    "internal_reviewer": request["internal_reviewer"],
    "external_reviewer": request["external_reviewer"],
    "pdf_file": request["pdf_file"],
    "guide_grade": request["guide_grade"],
    "internal_grade": request["internal_grade"],
    "external_grade": request["external_grade"],
    "final_grade": request["final_grade"],
    "result": request["result"]
    }
    thesis_bank.append(thesis)
    save_data(THESIS_BANK_FILE , thesis_bank )
    
def remove_request_from_defense_requests (request , defense_requests :list) :
    defense_requests.remove(request)
    save_data(DEFENS_REQUEST_FILE , defense_requests )

def freeing_thesis_capacity(request) :
    theses = load_data(THESIS_FILE)
    for thesis in theses :
        if thesis['id'] == request['thesis_id'] : 
            thesis['capacity'] += 1
    save_data(THESIS_FILE , theses)

def freeing_guide_capacity(request) :
    users = load_data(USER_FILE)
    for user in users : 
        if user['name'] == request['professor'] : 
            user['guide_capacity'] +=1
    save_data(USER_FILE , users)

def freeing_reviewer_capacity(request):
    users = load_data(USER_FILE)
    for user in users : 
        if user['name'] == request['internal_reviewer'] : 
            user['reviewer_capacity'] += 1
    save_data(USER_FILE , users)

def finalize_defense( request , defense_requests) :
    if not grade_status(request) : 
        return
    final_grade = calculation_final_grade(request)
    request['final_grade'] = final_grade
    request["status"] = "completed"
    request['result'] = defense_result(final_grade)
    freeing_thesis_capacity(request)
    freeing_reviewer_capacity(request)
    freeing_guide_capacity(request)
    add_to_thesis_bank(request)
    remove_request_from_defense_requests(request , defense_requests)

def check_and_return_of_search_box(search_box :str) : 
    theses_bank = load_data(THESIS_BANK_FILE)
    found = False
    results = []
    for thesis in theses_bank : 
        if (
            search_box in thesis['title'].lower()  or
            check_the_keywords(thesis['keywords'] , search_box ) or
             search_box in thesis['professor'].lower() or
             search_box in str(thesis['year']) or  search_box in thesis['author'].lower() or
             search_box in thesis['internal_reviewer'].lower()
            ):
            found = True
            results.append(thesis)

    if  not found :
        return None
    else :
        return results

def check_the_keywords(keywords_thesis :list , search_box:str) :
    
    for keyword in keywords_thesis :
        if search_box in keyword.lower() :
            return True 
    return False
    
def search_in_theses_bank (search_box) :# title ,keyword , professor , year , student nmae , internal reviewer
    results = check_and_return_of_search_box(search_box)
    
    if not results : 
        print("no results found.")
        return
    print("\n")
    print("=" * 60)
    print("                THESIS BANK")
    print("=" * 60)
    for thesis in results :
        
        print(f"Title             : {thesis['title']}")
        print(f"Abstract          : {thesis['abstract']}")
        print(f"Keywords          : {",".join(thesis['keywords'])}")
        print(f"Author            : {thesis['author']}")
        print(f"Year              : {thesis['year']}")
        print(f"Internal Reviewers: {thesis['internal_reviewer']}")
        print(f"External Reviewers: {thesis['external_reviewer']}")
        print(f"Guide Professor   : {thesis['professor']}")
        print(f"Grade             : {range_grade(thesis['final_grade'])}")
        print("A (17 - 20)")
        print("B (13 - 17)")
        print("C (10 - 13)")
        print("D (Below 10)")
        print("-" * 60)

def range_grade(grade) :
    if   17 < grade <= 20 :
        return "A"
    elif 13 < grade <= 17 : 
        return "B"
    elif 10 <= grade <= 13 :
        return "C"
    else : 
        return "D"

