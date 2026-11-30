# SAKAKEJA — OOP1 TECHNICAL DEFENSE & ARCHITECTURE GUIDE

**Course:** Object-Oriented Programming 1 (OOP1)  
**Project:** SakaKeja Student Accommodation Management System  
**Team Members:** Roy Kiago, Ben Adem, Mutethya Nzioma, Lenny Kidavi  
**Language:** Python 3.12  
**Database:** MySQL 8.0  
**Framework:** FastAPI + Modern Vanilla JavaScript (ES Modules)  

---

## 1. System Architecture Overview

SakaKeja follows a modular **4-Tier Architecture**, enforcing strict Separation of Concerns:

```
[ Frontend: HTML5 / Tailwind / ES Modules ]
                     ▲
                     │ (JSON over HTTP REST API)
                     ▼
[ Presentation / Controller Layer: FastAPI Routers ]
                     ▲
                     │ (Method calls & Domain Objects)
                     ▼
[ Business Logic & Domain Models: Python OOP Classes ]
  - User (Base Class)
    ├── Student (Subclass)
    ├── Caretaker (Subclass)
    └── Admin (Subclass)
  - Accommodation (Entity)
  - AccommodationRequest (Entity)
  - Institution & Amenity (Entities)
                     ▲
                     │ (Data Access Objects)
                     ▼
[ Data Access Layer (DAOs) & DatabaseConnection Singleton ]
                     ▲
                     │ (Parameterized SQL Queries via mysql-connector-python)
                     ▼
[ Relational Database: MySQL 8.0 `sakakeja` ]
  - users, institutions, accommodation, amenities,
    accommodation_amenities, accommodation_request, listing_reviews
```

---

## 2. Object-Oriented Programming (OOP) Implementation

### 2.1 Encapsulation
- **Where to show the lecturer:** `backend/models/user.py`, `backend/models/accommodation.py`, and `backend/db/connection.py`.
- **How it works:**
  - Instance variables are prefixed with an underscore (e.g., `_monthly_rent`, `_available_rooms`, `_user_id`) to denote protected attributes.
  - Public access and integrity validation are strictly managed via Python properties (`@property` and `@setter`).
  - Example in `Accommodation`:
    ```python
    @property
    def monthly_rent(self) -> float:
        return self._monthly_rent

    @monthly_rent.setter
    def monthly_rent(self, value: float) -> None:
        val = float(value)
        if val <= 0:
            raise ValueError("Monthly rent must be strictly greater than 0.")
        self._monthly_rent = val
    ```
  - `DatabaseConnection` encapsulates connection credentials, cursor pooling, and exception management so business models never touch raw socket handles.

### 2.2 Inheritance
- **Where to show the lecturer:** `backend/models/user.py`, `backend/models/student.py`, `backend/models/caretaker.py`, and `backend/models/admin.py`.
- **How it works:**
  - `User` is the base class containing common fields (`user_id`, `full_name`, `email`, `phone_number`, `account_status`, `created_at`).
  - `Student`, `Caretaker`, and `Admin` extend `User` using `super().__init__(...)`.
  - Example in `Student`:
    ```python
    class Student(User):
        def __init__(self, user_id, full_name, email, phone_number, account_status="active", created_at=None):
            super().__init__(
                user_id=user_id,
                full_name=full_name,
                email=email,
                phone_number=phone_number,
                role="student",
                account_status=account_status,
                created_at=created_at,
            )
    ```

### 2.3 Polymorphism
- **Where to show the lecturer:** `get_dashboard_summary()` declared in `User` and overridden in each child class.
- **How it works:**
  - The abstract method `get_dashboard_summary()` in `User` defines a common interface.
  - `Student.get_dashboard_summary()` returns student exploration data.
  - `Caretaker.get_dashboard_summary()` returns property and vacancy metrics.
  - `Admin.get_dashboard_summary()` returns administrative audit and oversight metrics.
  - Python dynamically dispatches the correct implementation at runtime depending on the object's class.

### 2.4 Abstraction & Modularity
- **Where to show the lecturer:** `backend/dao/` (Data Access Objects).
- **How it works:**
  - Application logic and API controllers never write raw SQL queries.
  - All SQL is isolated inside DAOs (`UserDAO`, `AccommodationDAO`, `RequestDAO`, `InstitutionDAO`).
  - If the database engine ever changes from MySQL to PostgreSQL or SQLite, only the DAOs and connection class change — zero changes are needed in the business models or frontend.

---

## 3. Database Connection & Security

1. **Singleton Design Pattern:**
   - `DatabaseConnection` maintains a single active connection instance across the application lifecycle, avoiding connection exhaustion.
2. **Context-Managed Cursors:**
   - Using Python's `@contextmanager`, every query uses `with DatabaseConnection.get_cursor() as cursor:`, guaranteeing that cursors are closed even if an exception occurs.
3. **SQL Injection Prevention:**
   - **All queries are strictly parameterized** using `%s` placeholders (e.g. `cursor.execute("SELECT * FROM users WHERE email = %s", (email,))`). No string concatenation is used.
4. **Password Hashing:**
   - Passwords are never stored in plain text.
   - We utilize PBKDF2-HMAC-SHA256 with 100,000 iterations and a cryptographically random 16-byte salt (`pbkdf2:sha256:100000:<salt>:<hash>`).
5. **Environment Variable Protection:**
   - Credentials reside in `.env`, which is strictly excluded from version control via `.gitignore`.
   - `.env.example` is committed as a reference template.

---

## 4. How to Run the 5 Academic Demonstrations

### Demonstration 1: Database Retrieval
1. Open your browser to `http://localhost:8000/static/student.html` (or log in as `amani@cuea.edu` / `Student123!`).
2. Point out that the accommodations shown (e.g. "Greenview Apartments", "Elite Studios", "Sunrise Hostels") are loaded via `GET /api/accommodations` directly from MySQL.
3. In MySQL Workbench, show:
   ```sql
   SELECT accommodation_name, location, monthly_rent, available_rooms, approval_status FROM accommodation;
   ```

### Demonstration 2: Student Registration
1. In `http://localhost:8000/static/index.html`, click **Create Account**.
2. Enter a new student's details (e.g. name "Dennis Otieno", email "dennis@cuea.edu", phone "0711223344", password "MyPass123!").
3. Click **Send Confirmation Code**.
4. In the OTP screen, enter code `123456` (or the random code printed in the backend terminal).
5. Click **Confirm Email & Continue**.
6. Switch to MySQL Workbench and execute:
   ```sql
   SELECT user_id, full_name, email, role, password, created_at FROM users ORDER BY user_id DESC LIMIT 1;
   ```
7. Point out to your lecturer:
   - The new record is present in MySQL.
   - The password is cryptographically hashed with PBKDF2 (`pbkdf2:sha256:...`).

### Demonstration 3: Secure Login
1. Log out or open `index.html`.
2. Sign in using the newly created credentials (`dennis@cuea.edu` / `MyPass123!`).
3. Explain to the lecturer:
   - Python extracts the user record by email.
   - It retrieves the stored salt and iterations from the hash.
   - It hashes the input password and performs constant-time comparison via `hmac.compare_digest()`.
   - An authenticated session token is issued, redirecting Dennis to `student.html`.

### Demonstration 4: Accommodation Request
1. While logged in as a student in `student.html`, click **Book / View** on any property.
2. Select "Schedule Physical Viewing", pick a date, type a message (e.g., "Requesting viewing on Friday"), and click **Submit Request**.
3. Open MySQL Workbench and execute:
   ```sql
   SELECT * FROM accommodation_request ORDER BY request_id DESC LIMIT 1;
   ```
4. Point out the newly inserted row linking the student (`user_id`), property (`accommodation_id`), date, and status (`pending`).

### Demonstration 5: Caretaker & Administrator Governance
1. Log in as Caretaker (`bob@sakakeja.co.ke` / `Caretaker123!`).
2. Go to **Viewing & Booking Requests** tab and click **Approve** on Dennis's request.
3. Switch to MySQL Workbench and query:
   ```sql
   SELECT request_id, request_status FROM accommodation_request ORDER BY request_id DESC LIMIT 1;
   ```
   (Status will now show `approved`).
4. Log in as Administrator (`admin@sakakeja.co.ke` / `Admin123!`).
5. In the **Accommodations** tab, click **Approve** or **Reject** on a listing.
6. Check MySQL:
   ```sql
   SELECT * FROM listing_reviews ORDER BY review_id DESC LIMIT 1;
   ```
   (Shows the administrative review decision and notes recorded in MySQL).

---

## 5. Potential Lecturer Questions & Answers

**Q1: Why did you use Object-Oriented Programming instead of writing raw SQL inside route handlers?**  
*Answer:*  
"By separating our system into Domain Models (`User`, `Student`, `Accommodation`) and Data Access Objects (`UserDAO`), we adhere to the Single Responsibility Principle and Encapsulation. The domain models enforce business rules (such as validating that room counts and rent are positive numbers), while the DAOs handle data persistence. This makes the code modular, maintainable, and testable."

**Q2: What design pattern did you use for the database connection and why?**  
*Answer:*  
"We implemented the **Singleton Pattern** in `DatabaseConnection`. In a web application, opening a new TCP connection to MySQL for every incoming HTTP request creates excessive overhead and can exhaust database connections. The Singleton pattern ensures our application reuses a single, managed connection pool and provides context-managed cursors that close cleanly after query execution."

**Q3: How does your application prevent SQL Injection?**  
*Answer:*  
"We strictly use **parameterized queries** in all Data Access Objects using `mysql-connector-python`'s tuple parameters (`cursor.execute(sql, (param1, param2))`). We never use Python string concatenation or formatted strings (`f-strings`) for SQL statements. The database driver automatically escapes special characters and treats inputs as literals rather than executable SQL."

**Q4: How did you implement Polymorphism?**  
*Answer:*  
"Our abstract base class `User` defines the method `get_dashboard_summary()`. Each derived class (`Student`, `Caretaker`, `Admin`) overrides this method to return role-specific information. At runtime, Python determines the object's actual class and calls the appropriate implementation without needing complex `if/else` checks."

**Q5: How does the frontend communicate with the backend?**  
*Answer:*  
"The frontend uses the asynchronous JavaScript `fetch()` API (`frontend/js/core/api.js`) to send HTTP requests (`GET`, `POST`, `PATCH`) to our Python FastAPI server (`http://localhost:8000/api`). Data is transmitted in JSON format. Upon login, the backend issues an authenticated Bearer token that the frontend includes in the `Authorization` HTTP header for protected operations."

---

## 6. How to Run the Project

1. Ensure the MySQL server (`MySQL80`) is running.
2. In the project root (`c:\dev\Saka Keja`), execute:
   ```bash
   python run.py
   ```
3. The script will:
   - Verify the MySQL database connection.
   - Start the FastAPI backend server on port 8000.
   - Automatically launch your browser at `http://localhost:8000/static/index.html`.
