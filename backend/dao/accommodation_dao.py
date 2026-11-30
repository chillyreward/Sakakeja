"""
Accommodation DAO
Handles database interactions for accommodation, amenities, and listing reviews.
"""
from typing import Optional, List, Dict, Any
from backend.db.connection import DatabaseConnection
from backend.models.accommodation import Accommodation


class AccommodationDAO:
    """Encapsulates SQL operations for accommodations and linked amenities."""

    @classmethod
    def get_amenities_for_accommodation(cls, accommodation_id: int) -> List[Dict[str, Any]]:
        """Retrieves linked amenities for a property via the accommodation_amenities junction table."""
        sql = """
            SELECT a.amenity_id, a.amenity_name, a.description
            FROM amenities a
            INNER JOIN accommodation_amenities aa ON a.amenity_id = aa.amenity_id
            WHERE aa.accommodation_id = %s
        """
        return DatabaseConnection.execute_query(sql, (accommodation_id,))

    @classmethod
    def get_by_id(cls, accommodation_id: int) -> Optional[Accommodation]:
        sql = "SELECT * FROM accommodation WHERE accommodation_id = %s"
        row = DatabaseConnection.execute_query_one(sql, (accommodation_id,))
        if not row:
            return None
        amenities = cls.get_amenities_for_accommodation(accommodation_id)
        return Accommodation(
            accommodation_id=row["accommodation_id"],
            user_id=row["user_id"],
            institution_id=row["institution_id"],
            accommodation_name=row["accommodation_name"],
            location=row["location"],
            room_type=row["room_type"],
            monthly_rent=float(row["monthly_rent"]),
            available_rooms=row["available_rooms"],
            description=row["description"],
            approval_status=row["approval_status"],
            created_at=row["created_at"],
            amenities=amenities,
        )

    @classmethod
    def list_approved(
        cls,
        q: Optional[str] = None,
        room_type: Optional[str] = None,
        max_rent: Optional[float] = None,
    ) -> List[Dict[str, Any]]:
        """
        Retrieves approved accommodations matching student search filters.
        """
        sql = """
            SELECT acc.*, inst.institution_name
            FROM accommodation acc
            LEFT JOIN institutions inst ON acc.institution_id = inst.institution_id
            WHERE acc.approval_status = 'approved'
        """
        params: List[Any] = []

        if q:
            sql += " AND (LOWER(acc.accommodation_name) LIKE %s OR LOWER(acc.location) LIKE %s OR LOWER(inst.institution_name) LIKE %s)"
            pattern = f"%{q.lower().strip()}%"
            params.extend([pattern, pattern, pattern])

        if room_type:
            sql += " AND acc.room_type = %s"
            params.append(room_type.strip())

        if max_rent and max_rent > 0:
            sql += " AND acc.monthly_rent <= %s"
            params.append(max_rent)

        sql += " ORDER BY acc.accommodation_id DESC"
        rows = DatabaseConnection.execute_query(sql, tuple(params))

        # Attach amenities to each accommodation
        results = []
        for r in rows:
            amenities = cls.get_amenities_for_accommodation(r["accommodation_id"])
            acc_obj = Accommodation(
                accommodation_id=r["accommodation_id"],
                user_id=r["user_id"],
                institution_id=r["institution_id"],
                accommodation_name=r["accommodation_name"],
                location=r["location"],
                room_type=r["room_type"],
                monthly_rent=float(r["monthly_rent"]),
                available_rooms=r["available_rooms"],
                description=r["description"],
                approval_status=r["approval_status"],
                created_at=r["created_at"],
                amenities=amenities,
            )
            data = acc_obj.to_dict()
            data["institution_name"] = r.get("institution_name", "")
            results.append(data)
        return results

    @classmethod
    def list_by_caretaker(cls, user_id: int) -> List[Dict[str, Any]]:
        """Retrieves properties managed by a specific caretaker."""
        sql = """
            SELECT acc.*, inst.institution_name
            FROM accommodation acc
            LEFT JOIN institutions inst ON acc.institution_id = inst.institution_id
            WHERE acc.user_id = %s
            ORDER BY acc.accommodation_id DESC
        """
        rows = DatabaseConnection.execute_query(sql, (user_id,))
        results = []
        for r in rows:
            amenities = cls.get_amenities_for_accommodation(r["accommodation_id"])
            acc_obj = Accommodation(
                accommodation_id=r["accommodation_id"],
                user_id=r["user_id"],
                institution_id=r["institution_id"],
                accommodation_name=r["accommodation_name"],
                location=r["location"],
                room_type=r["room_type"],
                monthly_rent=float(r["monthly_rent"]),
                available_rooms=r["available_rooms"],
                description=r["description"],
                approval_status=r["approval_status"],
                created_at=r["created_at"],
                amenities=amenities,
            )
            data = acc_obj.to_dict()
            data["institution_name"] = r.get("institution_name", "")
            results.append(data)
        return results

    @classmethod
    def list_all(cls, status: Optional[str] = None) -> List[Dict[str, Any]]:
        """Retrieves all accommodations, optionally filtered by status (Admin view)."""
        if status and status != "all":
            sql = "SELECT * FROM accommodation WHERE approval_status = %s ORDER BY accommodation_id DESC"
            rows = DatabaseConnection.execute_query(sql, (status,))
        else:
            sql = "SELECT * FROM accommodation ORDER BY accommodation_id DESC"
            rows = DatabaseConnection.execute_query(sql)

        results = []
        for r in rows:
            amenities = cls.get_amenities_for_accommodation(r["accommodation_id"])
            acc_obj = Accommodation(
                accommodation_id=r["accommodation_id"],
                user_id=r["user_id"],
                institution_id=r["institution_id"],
                accommodation_name=r["accommodation_name"],
                location=r["location"],
                room_type=r["room_type"],
                monthly_rent=float(r["monthly_rent"]),
                available_rooms=r["available_rooms"],
                description=r["description"],
                approval_status=r["approval_status"],
                created_at=r["created_at"],
                amenities=amenities,
            )
            results.append(acc_obj.to_dict())
        return results

    @classmethod
    def create(
        cls,
        user_id: int,
        institution_id: int,
        accommodation_name: str,
        location: str,
        room_type: str,
        monthly_rent: float,
        available_rooms: int,
        description: Optional[str] = None,
        amenity_ids: Optional[List[int]] = None,
    ) -> int:
        """Inserts a new accommodation and associates its amenities in a transaction."""
        sql = """
            INSERT INTO accommodation (
                user_id, institution_id, accommodation_name, description, location,
                room_type, monthly_rent, available_rooms, approval_status
            ) VALUES (%s, %s, %s, %s, %s, %s, %s, %s, 'pending')
        """
        params = (
            user_id,
            institution_id,
            accommodation_name.strip(),
            description.strip() if description else None,
            location.strip(),
            room_type.strip(),
            monthly_rent,
            available_rooms,
        )
        acc_id = DatabaseConnection.execute_non_query(sql, params)

        # Link selected amenities
        if amenity_ids:
            for aid in amenity_ids:
                try:
                    DatabaseConnection.execute_non_query(
                        "INSERT IGNORE INTO accommodation_amenities (accommodation_id, amenity_id) VALUES (%s, %s)",
                        (acc_id, aid),
                    )
                except Exception:
                    pass

        return acc_id

    @classmethod
    def update(
        cls,
        accommodation_id: int,
        monthly_rent: Optional[float] = None,
        available_rooms: Optional[int] = None,
    ) -> bool:
        """Updates monthly rent and room availability for a property."""
        updates = []
        params = []
        if monthly_rent is not None:
            updates.append("monthly_rent = %s")
            params.append(monthly_rent)
        if available_rooms is not None:
            updates.append("available_rooms = %s")
            params.append(available_rooms)

        if not updates:
            return False

        params.append(accommodation_id)
        sql = f"UPDATE accommodation SET {', '.join(updates)} WHERE accommodation_id = %s"
        DatabaseConnection.execute_non_query(sql, tuple(params))
        return True

    @classmethod
    def review_listing(
        cls,
        accommodation_id: int,
        admin_user_id: int,
        decision: str,
        review_notes: Optional[str] = None,
    ) -> bool:
        """Records an admin review verdict and updates the listing's approval_status."""
        # Update accommodation status
        new_status = "approved" if decision == "approved" else "rejected"
        sql_update = "UPDATE accommodation SET approval_status = %s WHERE accommodation_id = %s"
        DatabaseConnection.execute_non_query(sql_update, (new_status, accommodation_id))

        # Insert audit record in listing_reviews
        sql_review = """
            INSERT INTO listing_reviews (accommodation_id, user_id, decision, review_notes)
            VALUES (%s, %s, %s, %s)
        """
        DatabaseConnection.execute_non_query(
            sql_review,
            (accommodation_id, admin_user_id, decision, review_notes),
        )
        return True
