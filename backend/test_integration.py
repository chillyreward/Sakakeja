"""
SakaKeja Comprehensive System Integration Tests
Validates that every REST API endpoint communicates with the live Python backend
and executes real operations against the MySQL database.
"""
import requests
import json
import time

BASE_URL = "http://127.0.0.1:8000/api"

def test_system():
    print("=" * 70)
    print("SAKAKEJA — END-TO-END SYSTEM INTEGRATION TESTS")
    print("=" * 70)

    # 1. Health Check
    print("\n[Test 1] Health Check & Database Connection:")
    r = requests.get(f"{BASE_URL}/health")
    assert r.status_code == 200, f"Expected 200, got {r.status_code}"
    health = r.json()
    print(f"    Response: {health}")
    assert health["database_connected"] is True, "Database not connected!"
    print("    -> PASS")

    # 2. Get Accommodations (Demonstration 1)
    print("\n[Test 2] Student Accommodations Retrieval (Demonstration 1):")
    r = requests.get(f"{BASE_URL}/accommodations")
    assert r.status_code == 200
    accs = r.json()
    print(f"    Retrieved {len(accs)} verified accommodations from MySQL.")
    for a in accs[:2]:
        print(f"    - {a['accommodation_name']} in {a['location']} | Rent: KES {a['monthly_rent']} | Amenities: {len(a.get('amenities', []))}")
    assert len(accs) > 0, "No accommodations returned!"
    print("    -> PASS")

    # 3. Institutions and Amenities Catalog
    print("\n[Test 3] Institutions and Amenities Catalog:")
    r_inst = requests.get(f"{BASE_URL}/institutions")
    r_am = requests.get(f"{BASE_URL}/amenities")
    assert r_inst.status_code == 200 and r_am.status_code == 200
    print(f"    Retrieved {len(r_inst.json())} institutions and {len(r_am.json())} amenities.")
    print("    -> PASS")

    # 4. User Registration Flow (Demonstration 2)
    test_email = f"student_test_{int(time.time())}@cuea.edu"
    print(f"\n[Test 4] User Registration Flow (Demonstration 2):")
    print(f"    Registering: {test_email}")
    signup_payload = {
        "full_name": "Test Student Dennis",
        "email": test_email,
        "phone_number": "0798765432",
        "role": "student",
        "password": "SecurePassword123!",
    }
    r = requests.post(f"{BASE_URL}/auth/signup", json=signup_payload)
    assert r.status_code == 200, f"Signup failed: {r.text}"
    print(f"    Signup Response: {r.json()['message']}")

    # Confirm with master code 123456
    verify_payload = {"email": test_email, "code": "123456"}
    r = requests.post(f"{BASE_URL}/auth/verify-otp", json=verify_payload)
    assert r.status_code == 200, f"OTP verification failed: {r.text}"
    session = r.json()
    print(f"    OTP Verified! Issued session for user_id: {session['user_id']} | Role: {session['role']}")
    student_token = session["access_token"]
    student_headers = {"Authorization": f"Bearer {student_token}"}
    print("    -> PASS")

    # 5. User Login (Demonstration 3)
    print("\n[Test 5] User Authentication / Login (Demonstration 3):")
    login_payload = {"email": test_email, "password": "SecurePassword123!"}
    r = requests.post(f"{BASE_URL}/auth/login", json=login_payload)
    assert r.status_code == 200, f"Login failed: {r.text}"
    login_res = r.json()
    print(f"    Login successful! Authenticated as: {login_res['full_name']} ({login_res['role']})")
    print("    -> PASS")

    # 6. Submit Accommodation Request (Demonstration 4)
    print("\n[Test 6] Submit Accommodation Request (Demonstration 4):")
    req_payload = {
        "accommodation_id": accs[0]["accommodation_id"],
        "request_type": "viewing",
        "preferred_date": "2026-12-01",
        "preferred_time": "2026-12-01",
        "message": "Hello, I would like to schedule a physical viewing on Monday morning.",
        "request_status": "pending",
    }
    r = requests.post(f"{BASE_URL}/requests", json=req_payload, headers=student_headers)
    assert r.status_code == 201, f"Request failed: {r.text}"
    new_req_id = r.json()["request_id"]
    print(f"    Created Request ID: {new_req_id} for accommodation '{accs[0]['accommodation_name']}'.")
    print("    -> PASS")

    # 7. Caretaker Portal Operations
    print("\n[Test 7] Caretaker Portal (View Requests & Update Room Rate/Status):")
    r = requests.get(f"{BASE_URL}/caretaker/requests")
    assert r.status_code == 200
    caretaker_reqs = r.json()
    print(f"    Caretaker received {len(caretaker_reqs)} student requests.")

    # Approve the student request
    r = requests.patch(f"{BASE_URL}/requests/{new_req_id}/status", json={"request_status": "approved"})
    assert r.status_code == 200
    print(f"    Approved request ID {new_req_id}.")

    # Update room vacancy
    target_acc_id = accs[0]["accommodation_id"]
    r = requests.patch(f"{BASE_URL}/accommodations/{target_acc_id}", json={"available_rooms": 8, "monthly_rent": 14500.0})
    assert r.status_code == 200
    print(f"    Updated accommodation ID {target_acc_id}: Available rooms = 8, Rent = KES 14,500.")
    print("    -> PASS")

    # 8. Admin Panel Operations (Demonstration 5)
    print("\n[Test 8] Admin Panel Metrics, User Auditing & Listing Review (Demonstration 5):")
    r = requests.get(f"{BASE_URL}/admin/dashboard")
    assert r.status_code == 200
    dashboard = r.json()
    print(f"    Admin Dashboard KPI:")
    print(f"    - Total Users: {dashboard['total_users']}")
    print(f"    - Active Listings: {dashboard['active_listings']}")
    print(f"    - Pending Accommodations: {dashboard['pending_accommodations']}")
    print(f"    - Total Institutions: {dashboard['total_institutions']}")

    # Toggle user status
    r = requests.patch(f"{BASE_URL}/admin/users/{session['user_id']}/status")
    assert r.status_code == 200
    toggled = r.json()
    print(f"    Toggled user {toggled['full_name']} status to: {toggled['account_status']}")

    # Restore to active
    requests.patch(f"{BASE_URL}/admin/users/{session['user_id']}/status")

    # Review accommodation
    r = requests.post(
        f"{BASE_URL}/admin/accommodations/{target_acc_id}/review",
        json={"decision": "approved", "review_notes": "Meets academic safety standards."},
    )
    assert r.status_code == 200
    print(f"    Admin reviewed accommodation ID {target_acc_id}: Approved with notes.")
    print("    -> PASS")

    print("\n" + "=" * 70)
    print("[SUCCESS] ALL 8 INTEGRATION TESTS PASSED WITH 100% SUCCESS!")
    print("=" * 70)

if __name__ == "__main__":
    test_system()
