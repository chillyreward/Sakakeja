"""
Institution and Amenity DAO
Handles SQL operations for accredited institutions and available amenities.
"""
from typing import List, Dict, Any, Optional
from backend.db.connection import DatabaseConnection
from backend.models.institution import Institution, Amenity


class InstitutionDAO:
    """Encapsulates SQL operations for institutions and amenities master catalogs."""

    @classmethod
    def list_institutions(cls) -> List[Dict[str, Any]]:
        sql = "SELECT * FROM institutions ORDER BY institution_name ASC"
        rows = DatabaseConnection.execute_query(sql)
        return [
            Institution(
                institution_id=r["institution_id"],
                institution_name=r["institution_name"],
                location=r["location"],
                institution_type=r["institution_type"],
            ).to_dict()
            for r in rows
        ]

    @classmethod
    def create_institution(cls, name: str, location: str, institution_type: str = "university") -> int:
        sql = """
            INSERT INTO institutions (institution_name, location, institution_type)
            VALUES (%s, %s, %s)
        """
        return DatabaseConnection.execute_non_query(sql, (name.strip(), location.strip(), institution_type.strip()))

    @classmethod
    def list_amenities(cls) -> List[Dict[str, Any]]:
        sql = "SELECT * FROM amenities ORDER BY amenity_name ASC"
        rows = DatabaseConnection.execute_query(sql)
        return [
            Amenity(
                amenity_id=r["amenity_id"],
                amenity_name=r["amenity_name"],
                description=r["description"],
            ).to_dict()
            for r in rows
        ]

    @classmethod
    def create_amenity(cls, name: str, description: Optional[str] = None) -> int:
        sql = "INSERT INTO amenities (amenity_name, description) VALUES (%s, %s)"
        return DatabaseConnection.execute_non_query(sql, (name.strip(), description.strip() if description else None))
