"""
SakaKeja Database Seeding Script
Populates standard educational institutions, amenities, and test accounts
for smooth student, caretaker, and admin demonstrations.
"""
import sys
from pathlib import Path

root_dir = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(root_dir))

from backend.db.connection import DatabaseConnection
from backend.services.auth_service import AuthService
from backend.dao.user_dao import UserDAO
from backend.dao.institution_dao import InstitutionDAO
from backend.dao.accommodation_dao import AccommodationDAO

def seed():
    print("=" * 60)
    print("SAKAKEJA — DATABASE SEEDING & PREPARATION")
    print("=" * 60)

    # 1. Institutions
    institutions = [
        ("Catholic University of Eastern Africa (CUEA)", "Lang'ata / Karen, Nairobi", "university"),
        ("Strathmore University", "Madaraka, Nairobi", "university"),
        ("Kenyatta University", "Kahawa, Nairobi", "university"),
        ("University of Nairobi", "Nairobi CBD / Parklands", "university"),
    ]
    for name, loc, itype in institutions:
        try:
            InstitutionDAO.create_institution(name, loc, itype)
            print(f"[+] Added Institution: {name}")
        except Exception:
            pass  # Already exists

    # 2. Amenities
    amenities = [
        ("High-Speed Wi-Fi", "Uncapped fiber internet connection"),
        ("24/7 Security & CCTV", "Biometric gate entry and surveillance"),
        ("Borehole Water", "Uninterrupted clean water supply"),
        ("Study Desk", "Ergonomic study furniture per room"),
        ("Backup Generator", "Automatic power backup for lighting and Wi-Fi"),
    ]
    for name, desc in amenities:
        try:
            InstitutionDAO.create_amenity(name, desc)
            print(f"[+] Added Amenity: {name}")
        except Exception:
            pass

    # 3. Standard Accounts
    accounts = [
        ("Admin User", "admin@sakakeja.co.ke", "0745678901", "admin", "Admin123!"),
        ("Bob Smith", "bob@sakakeja.co.ke", "0723456789", "caretaker", "Caretaker123!"),
        ("Amani Kamau", "amani@cuea.edu", "0712345678", "student", "Student123!"),
    ]
    for name, email, phone, role, pwd in accounts:
        existing = UserDAO.get_by_email(email)
        if not existing:
            hashed = AuthService.hash_password(pwd)
            uid = UserDAO.create_user(name, email, phone, role, hashed, "active")
            print(f"[+] Created User: {name} ({role}) -> {email} with ID {uid}")
        else:
            print(f"[*] User already exists: {email}")

    # 4. Standard Accommodations
    caretaker_row = UserDAO.get_by_email("bob@sakakeja.co.ke")
    caretaker_id = caretaker_row["user_id"] if caretaker_row else 2

    # Get institution IDs
    inst_rows = DatabaseConnection.execute_query("SELECT institution_id, institution_name FROM institutions")
    inst_map = {r["institution_name"]: r["institution_id"] for r in inst_rows}
    cuea_id = inst_map.get("Catholic University of Eastern Africa (CUEA)", 1)
    strath_id = inst_map.get("Strathmore University", 1)

    existing_accs = DatabaseConnection.execute_query("SELECT COUNT(*) AS cnt FROM accommodation")
    if existing_accs[0]["cnt"] <= 1:
        # Add a couple of approved properties
        props = [
            (caretaker_id, cuea_id, "Sunrise Hostels", "Rongai / Lang'ata", "single", 15000.0, 5, "Spacious single rooms 5 mins walk from CUEA gate with fiber Wi-Fi and hot showers.", "approved"),
            (caretaker_id, strath_id, "Elite Studios", "Madaraka, Nairobi", "studio", 12000.0, 3, "Modern self-contained studio apartments near Strathmore with rooftop lounge.", "approved"),
            (caretaker_id, cuea_id, "Greenview Apartments", "Karen, Nairobi", "one_bedroom", 18000.0, 2, "Quiet 1-bedroom student apartments with private balcony and 24/7 biometric security.", "approved"),
        ]
        for cid, iid, aname, loc, rtype, rent, rooms, desc, status in props:
            sql = """
                INSERT INTO accommodation (user_id, institution_id, accommodation_name, location, room_type, monthly_rent, available_rooms, description, approval_status)
                VALUES (%s, %s, %s, %s, %s, %s, %s, %s, %s)
            """
            acc_id = DatabaseConnection.execute_non_query(sql, (cid, iid, aname, loc, rtype, rent, rooms, desc, status))
            # Link amenities
            DatabaseConnection.execute_non_query("INSERT IGNORE INTO accommodation_amenities (accommodation_id, amenity_id) VALUES (%s, 1), (%s, 2)", (acc_id, acc_id))
            print(f"[+] Seeded Accommodation: {aname} (ID {acc_id})")

    # Update Green Valley Hostel (id:1) to approved if pending
    DatabaseConnection.execute_non_query("UPDATE accommodation SET approval_status = 'approved' WHERE accommodation_id = 1")
    DatabaseConnection.execute_non_query("INSERT IGNORE INTO accommodation_amenities (accommodation_id, amenity_id) VALUES (1, 1), (1, 2)")

    print("\n[SUCCESS] Database seeding completed successfully!")

if __name__ == "__main__":
    seed()
