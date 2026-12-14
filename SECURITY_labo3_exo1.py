# Exercise 01: Access Control Models

# ==========================================
# PART A: Discretionary Access Control (DAC)
# ==========================================

users = ["Alice", "Bob", "Charlie"]

resources = {
    "grades.txt": {
        "owner": "Alice",
        "permissions": {}
    }
}


def grant_access(owner, resource, user, permission):

    if resource not in resources:
        print("Resource does not exist.")
        return

    if resources[resource]["owner"] != owner:
        print("Only the owner can grant access.")
        return

    if user not in users:
        print("User does not exist.")
        return

    if permission not in ("read", "write"):
        print("Invalid permission.")
        return

    user_permissions = resources[resource]["permissions"].setdefault(user, [])

    if permission not in user_permissions:
        user_permissions.append(permission)

    print(f"{permission} permission granted to {user}.")


def check_dac_access(user, resource, permission):

    if resource not in resources or user not in users:
        return False

    if user == resources[resource]["owner"]:
        return True

    permissions = resources[resource]["permissions"]

    return permission in permissions.get(user, [])


print("\n========== PART A: DAC ==========")

print("Bob before permission:",
      check_dac_access("Bob", "grades.txt", "read"))

grant_access("Alice", "grades.txt", "Bob", "read")

print("Bob after permission:",
      check_dac_access("Bob", "grades.txt", "read"))


# ==========================================
# PART B: Role-Based Access Control (RBAC)
# ==========================================

roles = {
    "Student": [
        "view_courses",
        "submit_assignment"
    ],

    "Teacher": [
        "view_courses",
        "view_grades",
        "edit_grades",
        "view_exam_doc"
    ],

    "Administrator": [
        "view_courses",
        "submit_assignment",
        "view_grades",
        "edit_grades",
        "manage_users",
        "view_exam_doc"
    ]
}

user_roles = {
    "Alice": "Student",
    "Bob": "Teacher",
    "Charlie": "Administrator"
}


def check_rbac_access(user, permission):

    if user not in user_roles:
        return False

    role = user_roles[user]

    return permission in roles[role]


print("\n========== PART B: RBAC ==========")

print("Can Student edit grades?",
      check_rbac_access("Alice", "edit_grades"))

print("Can Teacher view grades?",
      check_rbac_access("Bob", "view_grades"))


# ==========================================
# PART C1: Mandatory Access Control (MAC)
# ==========================================

security_levels = {
    "Public": 1,
    "Confidential": 2,
    "Restricted": 3
}

resource_labels = {
    "courses.txt": "Public",
    "grades.txt": "Confidential",
    "exam.txt": "Restricted"
}

user_clearance = {
    "Alice": "Public",
    "Bob": "Confidential",
    "Charlie": "Restricted"
}


def check_mac_access(user, resource):

    if user not in user_clearance:
        return False

    if resource not in resource_labels:
        return False

    user_level = security_levels[user_clearance[user]]

    resource_level = security_levels[resource_labels[resource]]

    return user_level >= resource_level


print("\n========== PART C1: MAC ==========")

print("Alice can access exam.txt?",
      check_mac_access("Alice", "exam.txt"))

print("Charlie can access exam.txt?",
      check_mac_access("Charlie", "exam.txt"))


# ==========================================
# PART C2: Attribute-Based Access Control (ABAC)
# ==========================================

from datetime import time

user_attributes = {
    "Alice": {
        "department": "Computer Science",
        "role": "Student"
    },

    "Bob": {
        "department": "Computer Science",
        "role": "Teacher"
    },

    "Charlie": {
        "department": "Medicine",
        "role": "Teacher"
    }
}


def check_abac_access(user, access_time):

    if user not in user_attributes:
        return False

    attributes = user_attributes[user]
    correct_department = (
        attributes["department"] == "Computer Science"
    )

    correct_role = (
        attributes["role"] == "Teacher"
    )

    permitted_time = (
        time(9, 0) <= access_time <= time(17, 0)
    )

    return correct_department and correct_role and permitted_time


print("\n========== PART C2: ABAC ==========")

print("Bob at 10:00:",
      check_abac_access("Bob", time(10, 0)))

print("Charlie at 10:00:",
      check_abac_access("Charlie", time(10, 0)))

print("Bob at 20:00:",
      check_abac_access("Bob", time(20, 0)))


# ==========================================
# PART C3: Compare RBAC and ABAC
# ==========================================

print("\n========== RBAC vs ABAC ==========")

print("\nTest Case 1: Bob")

print("RBAC:",
      check_rbac_access("Bob", "view_exam_doc"))

print("ABAC:",
      check_abac_access("Bob", time(10, 0)))


print("\nTest Case 2: Charlie")

print("RBAC:",
      check_rbac_access("Charlie", "view_exam_doc"))

print("ABAC:",
      check_abac_access("Charlie", time(10, 0)))