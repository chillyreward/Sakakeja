"""
Accommodation Request DAO
Handles persistence for viewing and booking requests submitted by students.
"""
from typing import Optional, List, Dict, Any
from backend.db.connection import DatabaseConnection
from backend.models.request import AccommodationRequest


class RequestDAO:
    """Encapsulates SQL operations for the accommodation_request table."""

    @classmethod
    def create_request(
        cls,
        user_id: int,
        accommodation_id: int,
        request_type: str,
        preferred_date: Optional[str] = None,
        preferred_time: Optional[str] = None,
        message: Optional[str] = None,
        request_status: str = "pending",
    ) -> int:
        """Inserts a new student viewing/booking request."""
        sql = """
            INSERT INTO accommodation_request (
                user_id, accommodation_id, request_type, preferred_date,
                preferred_time, message, request_status
            ) VALUES (%s, %s, %s, %s, %s, %s, %s)
        """
        params = (
            user_id,
            accommodation_id,
            request_type,
            preferred_date,
            preferred_time or preferred_date,
            message,
            request_status,
        )
        return DatabaseConnection.execute_non_query(sql, params)

    @classmethod
    def list_by_caretaker(cls, caretaker_user_id: int) -> List[Dict[str, Any]]:
        """
        Retrieves requests for properties managed by a specific caretaker.
        Joins with users to get student name, and accommodation to get property name.
        """
        sql = """
            SELECT 
                r.request_id, r.user_id, r.accommodation_id, r.request_type,
                r.preferred_date, r.preferred_time, r.message, r.request_status, r.created_at,
                u.full_name AS student_name,
                a.accommodation_name
            FROM accommodation_request r
            INNER JOIN accommodation a ON r.accommodation_id = a.accommodation_id
            INNER JOIN users u ON r.user_id = u.user_id
            WHERE a.user_id = %s
            ORDER BY r.request_id DESC
        """
        rows = DatabaseConnection.execute_query(sql, (caretaker_user_id,))
        results = []
        for row in rows:
            req_obj = AccommodationRequest(
                request_id=row["request_id"],
                user_id=row["user_id"],
                accommodation_id=row["accommodation_id"],
                request_type=row["request_type"],
                preferred_date=row["preferred_date"],
                preferred_time=row["preferred_time"],
                message=row["message"],
                request_status=row["request_status"],
                created_at=row["created_at"],
                student_name=row["student_name"],
                accommodation_name=row["accommodation_name"],
            )
            results.append(req_obj.to_dict())
        return results

    @classmethod
    def list_by_student(cls, student_user_id: int) -> List[Dict[str, Any]]:
        """Retrieves requests submitted by a specific student."""
        sql = """
            SELECT 
                r.request_id, r.user_id, r.accommodation_id, r.request_type,
                r.preferred_date, r.preferred_time, r.message, r.request_status, r.created_at,
                u.full_name AS student_name,
                a.accommodation_name
            FROM accommodation_request r
            INNER JOIN accommodation a ON r.accommodation_id = a.accommodation_id
            INNER JOIN users u ON r.user_id = u.user_id
            WHERE r.user_id = %s
            ORDER BY r.request_id DESC
        """
        rows = DatabaseConnection.execute_query(sql, (student_user_id,))
        results = []
        for row in rows:
            req_obj = AccommodationRequest(
                request_id=row["request_id"],
                user_id=row["user_id"],
                accommodation_id=row["accommodation_id"],
                request_type=row["request_type"],
                preferred_date=row["preferred_date"],
                preferred_time=row["preferred_time"],
                message=row["message"],
                request_status=row["request_status"],
                created_at=row["created_at"],
                student_name=row["student_name"],
                accommodation_name=row["accommodation_name"],
            )
            results.append(req_obj.to_dict())
        return results

    @classmethod
    def list_all(cls) -> List[Dict[str, Any]]:
        """Retrieves all requests for the Admin activity feed."""
        sql = """
            SELECT 
                r.request_id, r.user_id, r.accommodation_id, r.request_type,
                r.preferred_date, r.preferred_time, r.message, r.request_status, r.created_at,
                u.full_name AS student_name,
                a.accommodation_name
            FROM accommodation_request r
            INNER JOIN accommodation a ON r.accommodation_id = a.accommodation_id
            INNER JOIN users u ON r.user_id = u.user_id
            ORDER BY r.request_id DESC
        """
        rows = DatabaseConnection.execute_query(sql)
        results = []
        for row in rows:
            req_obj = AccommodationRequest(
                request_id=row["request_id"],
                user_id=row["user_id"],
                accommodation_id=row["accommodation_id"],
                request_type=row["request_type"],
                preferred_date=row["preferred_date"],
                preferred_time=row["preferred_time"],
                message=row["message"],
                request_status=row["request_status"],
                created_at=row["created_at"],
                student_name=row["student_name"],
                accommodation_name=row["accommodation_name"],
            )
            results.append(req_obj.to_dict())
        return results

    @classmethod
    def update_status(cls, request_id: int, request_status: str) -> bool:
        """Updates request status (approved, rejected, cancelled)."""
        sql = "UPDATE accommodation_request SET request_status = %s WHERE request_id = %s"
        DatabaseConnection.execute_non_query(sql, (request_status, request_id))
        return True
