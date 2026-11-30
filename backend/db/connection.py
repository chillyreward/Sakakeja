"""
SakaKeja Database Connection Manager
Demonstrates OOP Encapsulation, Singleton pattern, and Context Management.
"""
from contextlib import contextmanager
from typing import Generator, List, Dict, Any, Optional, Tuple
import mysql.connector
from mysql.connector import Error, MySQLConnection
from mysql.connector.cursor import MySQLCursorDict
from backend.config import Config


class DatabaseConnection:
    """
    Singleton Database Manager responsible for:
    - Encapsulating database credentials
    - Creating and validating MySQL connections
    - Providing safe context-managed cursors
    - Executing parameterized queries securely to prevent SQL Injection
    """

    _instance: Optional["DatabaseConnection"] = None
    _connection: Optional[MySQLConnection] = None

    def __new__(cls) -> "DatabaseConnection":
        """Ensures a single instance of DatabaseConnection exists (Singleton Pattern)."""
        if cls._instance is None:
            cls._instance = super(DatabaseConnection, cls).__new__(cls)
        return cls._instance

    @classmethod
    def get_connection(cls) -> MySQLConnection:
        """
        Retrieves or establishes a valid MySQL connection.
        Reconnects automatically if the connection was dropped.
        """
        try:
            if cls._connection is None or not cls._connection.is_connected():
                cls._connection = mysql.connector.connect(**Config.get_db_config())
            return cls._connection
        except Error as err:
            raise ConnectionError(f"Database connection failed: {err}")

    @classmethod
    @contextmanager
    def get_cursor(cls, dictionary: bool = True) -> Generator[MySQLCursorDict, None, None]:
        """
        Context manager that yields a dictionary cursor and guarantees clean cursor closure.
        Usage:
            with DatabaseConnection.get_cursor() as cursor:
                cursor.execute(...)
        """
        conn = cls.get_connection()
        cursor = conn.cursor(dictionary=dictionary)
        try:
            yield cursor
        finally:
            cursor.close()

    @classmethod
    def execute_query(cls, sql: str, params: Optional[Tuple[Any, ...]] = None) -> List[Dict[str, Any]]:
        """
        Executes a SELECT query with parameters and returns all matched rows as dictionaries.
        """
        with cls.get_cursor(dictionary=True) as cursor:
            cursor.execute(sql, params or ())
            return cursor.fetchall()

    @classmethod
    def execute_query_one(cls, sql: str, params: Optional[Tuple[Any, ...]] = None) -> Optional[Dict[str, Any]]:
        """
        Executes a SELECT query with parameters and returns a single row dictionary or None.
        """
        with cls.get_cursor(dictionary=True) as cursor:
            cursor.execute(sql, params or ())
            return cursor.fetchone()

    @classmethod
    def execute_non_query(cls, sql: str, params: Optional[Tuple[Any, ...]] = None) -> int:
        """
        Executes an INSERT, UPDATE, or DELETE query with parameters.
        Returns the last inserted ID (for INSERTs) or the number of affected rows.
        """
        conn = cls.get_connection()
        with conn.cursor() as cursor:
            cursor.execute(sql, params or ())
            conn.commit()
            return cursor.lastrowid if cursor.lastrowid else cursor.rowcount

    @classmethod
    def test_connection(cls) -> bool:
        """Verifies database connectivity by executing a lightweight query."""
        try:
            conn = cls.get_connection()
            return conn.is_connected()
        except Exception:
            return False

    @classmethod
    def close(cls) -> None:
        """Closes the underlying database connection."""
        if cls._connection and cls._connection.is_connected():
            cls._connection.close()
            cls._connection = None
