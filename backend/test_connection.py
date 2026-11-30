"""
Phase A Verification Script:
Verifies that Python connects to the existing MySQL database and retrieves actual records.
"""
import sys
from pathlib import Path

# Add project root to sys.path so backend module can be imported
root_dir = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(root_dir))

from backend.db.connection import DatabaseConnection

def main():
    print("=" * 60)
    print("SAKAKEJA — PHASE A: DATABASE CONNECTIVITY VERIFICATION")
    print("=" * 60)

    try:
        print("\n[1] Testing MySQL Connection...")
        is_connected = DatabaseConnection.test_connection()
        if not is_connected:
            print("[-] Connection failed!")
            sys.exit(1)
        print("[+] Successfully connected to MySQL database: 'sakakeja'!")

        print("\n[2] Retrieving records from 'institutions' table:")
        institutions = DatabaseConnection.execute_query("SELECT * FROM institutions")
        for inst in institutions:
            print(f"    - ID {inst['institution_id']}: {inst['institution_name']} ({inst['location']}) - {inst['institution_type']}")

        print("\n[3] Retrieving records from 'amenities' table:")
        amenities = DatabaseConnection.execute_query("SELECT * FROM amenities")
        for a in amenities:
            print(f"    - ID {a['amenity_id']}: {a['amenity_name']} ({a['description']})")

        print("\n[4] Retrieving records from 'users' table:")
        users = DatabaseConnection.execute_query("SELECT user_id, full_name, email, role, account_status FROM users")
        for u in users:
            print(f"    - ID {u['user_id']}: {u['full_name']} | Email: {u['email']} | Role: {u['role']} | Status: {u['account_status']}")

        print("\n[5] Retrieving records from 'accommodation' table:")
        accommodations = DatabaseConnection.execute_query("SELECT accommodation_id, accommodation_name, location, room_type, monthly_rent, available_rooms, approval_status FROM accommodation")
        for acc in accommodations:
            print(f"    - ID {acc['accommodation_id']}: {acc['accommodation_name']} in {acc['location']} | Rent: KES {acc['monthly_rent']} | Rooms: {acc['available_rooms']} | Status: {acc['approval_status']}")

        print("\n" + "=" * 60)
        print("[SUCCESS] Phase A Complete: Python successfully retrieved live records from MySQL!")
        print("=" * 60)

    except Exception as e:
        print(f"\n[-] Error encountered during Phase A verification: {e}")
        sys.exit(1)
    finally:
        DatabaseConnection.close()

if __name__ == "__main__":
    main()
