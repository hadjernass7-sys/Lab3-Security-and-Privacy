from datetime import datetime

# ==========================================
# 1. ROLES AND PERMISSIONS
# ==========================================

roles = {
    "Student": [
        "view_courses",
        "submit_assignment"
    ],

    "Teacher": [
        "view_courses",
        "view_grades",
        "edit_grades"
    ],

    "Administrator": [
        "manage_users",
        "view_courses",
        "view_grades",
        "edit_grades",
        "submit_assignment"
    ]
}


# ==========================================
# 2. USERS
# ==========================================

users = {
    "S001": {
        "name": "Alice",
        "role": "Student",
        "department": "Medicine",
        "status": "Active"
    },

    "S002": {
        "name": "Bob",
        "role": "Student",
        "department": "Medicine",
        "status": "Active"
    },

    "T001": {
        "name": "Charlie",
        "role": "Teacher",
        "department": "Computer Science",
        "status": "Active"
    },

    "A001": {
        "name": "David",
        "role": "Administrator",
        "department": "Administration",
        "status": "Active"
    }
}


# ==========================================
# 3. AUDIT LOG
# ==========================================

audit_log = []


def log_action(action):
    timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    audit_log.append(f"[{timestamp}] {action}")


# ==========================================
# 4. CREATE A USER
# ==========================================

def create_user():

    user_id = input("Enter user ID: ")

    if user_id in users:
        print("Error: User ID already exists!")
        return

    name = input("Enter user name: ")

    role = input(
        "Enter role (Student/Teacher/Administrator): "
    ).strip().title()

    if role not in roles:
        print("Error: Invalid role!")
        return

    department = input("Enter department: ")

    users[user_id] = {
        "name": name,
        "role": role,
        "department": department,
        "status": "Active"
    }

    log_action(f"User {user_id} created with role {role}")

    print("User created successfully!")


# ==========================================
# 5. ASSIGN OR CHANGE A ROLE
# ==========================================

def change_role():

    user_id = input("Enter user ID: ")

    if user_id not in users:
        print("Error: Unknown user!")
        return

    if users[user_id]["status"] != "Active":
        print("Error: Account is inactive!")
        return

    new_role = input("Enter new role: ").strip().title()

    if new_role not in roles:
        print("Error: Invalid role!")
        return

    old_role = users[user_id]["role"]

    users[user_id]["role"] = new_role

    log_action(
        f"User {user_id}: role changed from {old_role} to {new_role}"
    )

    print("Role updated successfully!")


# ==========================================
# 6. DISPLAY USER PERMISSIONS
# ==========================================

def display_permissions():

    user_id = input("Enter user ID: ")

    if user_id not in users:
        print("Error: Unknown user!")
        return

    user = users[user_id]

    print("\nUser Information")
    print("Name:", user["name"])
    print("Role:", user["role"])
    print("Department:", user["department"])
    print("Status:", user["status"])

    if user["status"] != "Active":
        print("Access denied: Account is inactive!")
        return

    print("\nPermissions:")

    for permission in roles[user["role"]]:
        print("-", permission)


# ==========================================
# 7. UPDATE USER INFORMATION
# ==========================================

def update_user():

    user_id = input("Enter user ID: ")

    if user_id not in users:
        print("Error: Unknown user!")
        return

    new_department = input("Enter new department: ")

    old_department = users[user_id]["department"]

    users[user_id]["department"] = new_department
    log_action(
        f"User {user_id}: department changed from "
        f"{old_department} to {new_department}"
    )

    print("User information updated successfully!")


# ==========================================
# 8. CHECK ACCESS
# ==========================================

def check_access(user_id, permission):

    if user_id not in users:
        return False

    user = users[user_id]

    if user["status"] != "Active":
        return False

    return permission in roles[user["role"]]


# ==========================================
# 9. DEACTIVATE AN ACCOUNT
# ==========================================

def deactivate_account():

    user_id = input("Enter user ID: ")

    if user_id not in users:
        print("Error: Unknown user!")
        return

    if users[user_id]["status"] == "Inactive":
        print("Account is already inactive!")
        return

    users[user_id]["status"] = "Inactive"

    log_action(f"User {user_id} account deactivated")

    print("Account deactivated successfully!")

    if check_access(user_id, "view_courses"):
        print("Access granted")
    else:
        print("Access denied: Account is inactive!")


# ==========================================
# 10. DISPLAY AUDIT LOG
# ==========================================

def display_audit_log():

    print("\n===== AUDIT LOG =====")

    if not audit_log:
        print("No operations recorded.")
        return

    for entry in audit_log:
        print(entry)


# ==========================================
# 11. MAIN MENU
# ==========================================

while True:

    print("\n===== IAM MANAGEMENT SYSTEM =====")

    print("1. Create a user")
    print("2. Assign or change a role")
    print("3. Display user permissions")
    print("4. Update user information")
    print("5. Deactivate an account")
    print("6. Display audit log")
    print("0. Exit")

    choice = input("Choose an option: ").strip()

    if choice == "1":
        create_user()

    elif choice == "2":
        change_role()

    elif choice == "3":
        display_permissions()

    elif choice == "4":
        update_user()

    elif choice == "5":
        deactivate_account()

    elif choice == "6":
        display_audit_log()

    elif choice == "0":
        print("Exiting IAM System. Goodbye!")
        break

    else:
        print("Invalid choice! Please try again.")