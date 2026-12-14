# Exercise 04: Single Sign-On (SSO) and Identity Federation

import secrets
import time


# ==========================================
# PART A: Understanding SSO
# ==========================================

print("========== PART A: UNDERSTANDING SSO ==========")

print("User: University Student")
print("Identity Provider (IdP): University A")
print("Service Provider 1: Moodle")
print("Service Provider 2: Library Portal")

print("\nSSO allows the user to authenticate once")
print("and access multiple services without entering")
print("the password again.")


# ==========================================
# PART B: Local SSO Simulation
# ==========================================

print("\n========== PART B: LOCAL SSO SIMULATION ==========")

# Fictitious user account
users = {
    "Alice": "student123"
}

# Store active sessions
active_sessions = {}

SESSION_DURATION = 300


# Identity Provider (IdP)
def authenticate_user(username, password):

    if username in users and users[username] == password:

        token = secrets.token_urlsafe(16)

        active_sessions[token] = {
            "user": username,
            "expires_at": time.time() + SESSION_DURATION
        }

        print("Authentication successful.")
        print("SSO session created.")

        return token

    print("Authentication failed.")
    return None


# Verify session
def verify_session(token):

    if not token:
        return False

    if token not in active_sessions:
        return False

    session = active_sessions[token]

    if time.time() >= session["expires_at"]:
        return False

    return True


# Service Provider 1: Moodle
def access_moodle(token):

    if verify_session(token):
        print("Moodle: Access granted.")
    else:
        print("Moodle: Access denied.")


# Service Provider 2: Library Portal
def access_library(token):

    if verify_session(token):
        print("Library Portal: Access granted.")
    else:
        print("Library Portal: Access denied.")


# Test successful authentication
print("\n--- Test 1: Correct credentials ---")

token = authenticate_user("Alice", "student123")

print("\nAccessing services:")

access_moodle(token)
access_library(token)


# Test missing token
print("\n--- Test 2: Missing token ---")

access_moodle(None)


# Test invalid token
print("\n--- Test 3: Invalid token ---")

access_library("invalid_token")


# Test expired token
print("\n--- Test 4: Expired token ---")

expired_token = secrets.token_urlsafe(16)

active_sessions[expired_token] = {
    "user": "Alice",
    "expires_at": time.time() - 10
}

access_moodle(expired_token)


# ==========================================
# PART C: Identity Federation
# ==========================================

print("\n========== PART C: IDENTITY FEDERATION ==========")

# University A is the home organization
# University B provides the external service

HOME_IDP = "University A"

TRUSTED_ISSUERS = ["University A"]

EXTERNAL_SERVICE = "UniversityB-Library"


# Create an identity assertion
def create_assertion(user_id, issuer, audience, expiration):

    assertion = {
        "user_id": user_id,
        "issuer": issuer,
        "audience": audience,
        "expiration_time": expiration
    }

    return assertion


# Validate identity assertion
def validate_assertion(assertion, service):

    if assertion["issuer"] not in TRUSTED_ISSUERS:
        return False

    if assertion["audience"] != service:
        return False

    if time.time() >= assertion["expiration_time"]:
        return False

    return True


# Create a valid assertion
valid_assertion = create_assertion(
    "Alice",
    HOME_IDP,
    EXTERNAL_SERVICE,
    time.time() + 300
)


# Test 1: Valid assertion
print("\n--- Test 1: Valid assertion ---")

print("Access granted:",
      validate_assertion(valid_assertion, EXTERNAL_SERVICE))


# Test 2: Unknown issuer
print("\n--- Test 2: Unknown issuer ---")

unknown_issuer = valid_assertion.copy()

unknown_issuer["issuer"] = "Unknown University"
print("Access granted:",
      validate_assertion(unknown_issuer, EXTERNAL_SERVICE))


# Test 3: Incorrect audience
print("\n--- Test 3: Incorrect audience ---")

wrong_audience = valid_assertion.copy()

wrong_audience["audience"] = "Wrong Service"

print("Access granted:",
      validate_assertion(wrong_audience, EXTERNAL_SERVICE))


# Test 4: Expired assertion
print("\n--- Test 4: Expired assertion ---")

expired_assertion = valid_assertion.copy()

expired_assertion["expiration_time"] = time.time() - 10

print("Access granted:",
      validate_assertion(expired_assertion, EXTERNAL_SERVICE))


print("\n========== END OF EXERCISE 04 ==========")