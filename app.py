{\rtf1\ansi\ansicpg1252\cocoartf2868
\cocoatextscaling0\cocoaplatform0{\fonttbl\f0\fswiss\fcharset0 Helvetica;}
{\colortbl;\red255\green255\blue255;}
{\*\expandedcolortbl;;}
\paperw11900\paperh16840\margl1440\margr1440\vieww29200\viewh18460\viewkind0
\pard\tx720\tx1440\tx2160\tx2880\tx3600\tx4320\tx5040\tx5760\tx6480\tx7200\tx7920\tx8640\pardirnatural\partightenfactor0

\f0\fs24 \cf0 import random\
\
grievances = []\
\
def generate_tracking_id():\
    return random.randint(10000, 99999)\
\
def submit_grievance():\
    print("\\nSubmit Grievance")\
\
    name = input("Enter your name: ").strip()\
    category = input("Enter category (Academic/Hostel/Admin/Other): ").strip()\
    description = input("Describe your issue: ").strip()\
\
    if name == "" or description == "":\
        print("All fields are required")\
        return\
\
    tracking_id = generate_tracking_id()\
\
    grievance = \{\
        "name": name,\
        "category": category,\
        "description": description,\
        "tracking_id": tracking_id,\
        "status": "Pending"\
    \}\
\
    grievances.append(grievance)\
\
    print("\\nGrievance submitted successfully")\
    print("Tracking ID:", tracking_id)\
\
def track_grievance():\
    print("\\nTrack Grievance")\
\
    try:\
        tid = int(input("Enter Tracking ID: "))\
    except:\
        print("Please enter a valid number")\
        return\
\
    for g in grievances:\
        if g["tracking_id"] == tid:\
            print("\\nDetails")\
            print("Name:", g["name"])\
            print("Category:", g["category"])\
            print("Description:", g["description"])\
            print("Status:", g["status"])\
            return\
\
    print("No grievance found with this ID")\
\
def admin_login():\
    print("\\nAdmin Login")\
\
    password = input("Enter password: ")\
\
    if password == "admin123":\
        admin_panel()\
    else:\
        print("Incorrect password")\
\
def admin_panel():\
    while True:\
        print("\\nAdmin Panel")\
        print("1. View all grievances")\
        print("2. Update status")\
        print("3. Exit")\
\
        choice = input("Enter choice: ")\
\
        if choice == "1":\
            view_all_grievances()\
        elif choice == "2":\
            update_status()\
        elif choice == "3":\
            break\
        else:\
            print("Invalid option")\
\
def view_all_grievances():\
    print("\\nAll Grievances")\
\
    if len(grievances) == 0:\
        print("No grievances submitted yet")\
        return\
\
    for g in grievances:\
        print("\\n----------------------")\
        print("Tracking ID:", g["tracking_id"])\
        print("Name:", g["name"])\
        print("Category:", g["category"])\
        print("Description:", g["description"])\
        print("Status:", g["status"])\
\
def update_status():\
    print("\\nUpdate Status")\
\
    try:\
        tid = int(input("Enter Tracking ID: "))\
    except:\
        print("Invalid input")\
        return\
\
    new_status = input("Enter new status (Pending/In Progress/Resolved): ").strip()\
\
    for g in grievances:\
        if g["tracking_id"] == tid:\
            g["status"] = new_status\
            print("Status updated successfully")\
            return\
\
    print("Tracking ID not found")\
\
def main():\
    while True:\
        print("\\nStudent Grievance System")\
        print("1. Submit Grievance")\
        print("2. Track Grievance")\
        print("3. Admin Login")\
        print("4. Exit")\
\
        choice = input("Enter your choice: ")\
\
        if choice == "1":\
            submit_grievance()\
        elif choice == "2":\
            track_grievance()\
        elif choice == "3":\
            admin_login()\
        elif choice == "4":\
            print("Exiting system")\
            break\
        else:\
            print("Invalid choice")\
\
if __name__ == "__main__":\
    main()}