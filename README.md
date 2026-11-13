# SakaKeja — University Student Accommodation & Hostel Management System

**Course:** Object-Oriented Programming 1 (OOP1)  
**Project Type:** University Group Project  
**Programming Language:** Python  
**Database Management System:** MySQL  

---

## 1. Project Title
**SakaKeja — An Object-Oriented Student Accommodation Management Platform**

*SakaKeja* (derived from the Kenyan colloquial phrase *"Saka Keja"*, meaning "finding a house/room") is a software solution designed to streamline how university and college students discover, inspect, and secure off-campus accommodation near their academic institutions.

---

## 2. Project Overview

Finding suitable, affordable, and secure housing is one of the most critical challenges confronting university and college students in Kenya and broader higher-education ecosystems. As universities expand admissions beyond on-campus bed capacities, the majority of students transition to off-campus private hostels and rental apartments.

**SakaKeja** is conceived as a comprehensive desktop/web software solution developed for the **Object-Oriented Programming 1 (OOP1)** course unit. The project models real-world accommodation workflows into an intuitive, modular software architecture using Python's Object-Oriented Programming principles, backed by a normalized MySQL relational database and an intuitive user interface.

The application serves three distinct user groups:
1. **Students:** Tertiary students looking for verified rental units, single rooms, bedsitters, studios, or shared apartments within close proximity to their campuses.
2. **Caretakers / Property Owners:** Hostel managers and landlords who list properties, maintain room availability, publish rental rates and amenities, and manage viewing/booking requests.
3. **System Administrators:** Authorized academic or administrative overseers responsible for vetting property listings, auditing caretaker activities, maintaining institution directories, and maintaining platform integrity.

---

## 3. Problem Statement

Tertiary institutions face acute on-campus housing shortages, forcing thousands of undergraduate and diploma students into unregulated off-campus housing markets each academic semester. Students encounter significant hurdles, including:

- **Fragmented Information & Rogue Middlemen:** Students frequently rely on informal street brokers (*"agents"*) who charge exorbitant viewing fees and occasionally promote non-existent or sub-standard rentals.
- **Distance & Institution Disconnect:** Accommodation listings often lack verifiable proximity indicators to specific campuses or faculties, leading students to commit to rentals situated in insecure or inconvenient locations.
- **Inaccurate Vacancy Reporting:** Students spend considerable time and transport money physically visiting hostels only to discover that advertised rooms are fully occupied.
- **Lack of Quality Assurance & Security:** Caretakers and landlords lack a structured channel to present their amenities (e.g., Wi-Fi, water supply, security), while students have no formal mechanism to request viewings or hold rooms before reporting for the semester.
- **Manual Record-Keeping:** Property managers frequently manage bookings through paper ledgers or casual phone text messages, resulting in double bookings, unfulfilled requests, and lost records.

---

## 4. Project Objectives

The main objective of the SakaKeja project is to design, model, and build an integrated accommodation management application that demonstrates sound software engineering and object-oriented programming paradigms.

### Specific Objectives:
1. **Centralize Student Housing Discovery:** Provide a unified repository of student accommodations categorized by affiliated universities, colleges, and geographical locations.
2. **Apply Object-Oriented Programming Concepts:** Model key domain entities (Users, Students, Caretakers, Administrators, Accommodations, Requests, Amenities) using Python OOP concepts including encapsulation, inheritance, polymorphism, and modular abstraction.
3. **Implement a Robust Relational Database:** Construct a 3rd Normal Form (3NF) relational database in MySQL ensuring referential integrity, domain constraints, and auditability.
4. **Facilitate Structured Interactions:** Enable transparent workflows for room viewing appointments and booking requests between students and property managers.
5. **Ensure Listing Authenticity:** Incorporate administrative review and verification workflows to ensure student safety and fraud prevention before listings go live.

---

## 5. Proposed Solution

SakaKeja bridges the divide between students, accommodation providers, and educational institutions by providing an end-to-end digital management system:

```mermaid
flowchart LR
    A[Student] -->|1. Searches Accommodations by Campus| B(SakaKeja Platform)
    C[Caretaker] -->|2. Posts Listing & Amenities| B
    D[Administrator] -->|3. Vets & Approves Listing| B
    A -->|4. Submits Viewing / Booking Request| B
    B -->|5. Routes Request| C
    C -->|6. Approves / Declines Request| A
```

- **Institutional Mapping:** Accommodations are tied directly to registered universities and colleges, enabling students to filter housing options tailored to their campus.
- **Granular Room Specifications:** Listings capture vital attributes including room type (`single`, `shared`, `studio`, `one_bedroom`, `other`), monthly rent, number of vacancies, and available amenities.
- **Two-Way Booking Workflow:** Students can submit formal viewing appointments or room reservation requests with preferred dates and notes, allowing caretakers to manage occupancy systematically.
- **Administrative Governance:** A dedicated review subsystem requires administrative approval for newly submitted listings, safeguarding students from exploitation.

---

## 6. Application Features

### 6.1 Student Module
- **User Registration & Secure Authentication:** Students can register using their full name, student email, phone number, and password.
- **Institution-Based Search & Discovery:** Filter available rooms by university/college, locality, room category, and budget thresholds.
- **Amenity Inspection:** View comprehensive facility checklists for each property (e.g., Wi-Fi, borehole water, 24/7 security, backup power).
- **Viewing & Booking Requests:** Submit formal requests for in-person viewings or reservation bookings with preferred visit dates and times.
- **Request Tracking:** Real-time visibility into whether a booking or viewing request is `pending`, `approved`, `rejected`, or `cancelled`.

### 6.2 Caretaker Module
- **Profile & Property Management:** Caretakers can register and maintain their property portfolio.
- **Listing Creation & Modification:** Post detailed housing descriptions, define room types, set monthly rent amounts, and link verified amenities.
- **Vacancy Tracking:** Update and manage the real-time count of available rooms to prevent overbooking.
- **Request Management:** Review incoming viewing and booking inquiries from registered students, with capability to accept or decline requests.

### 6.3 Administrator Module
- **Listing Moderation:** Review newly created property submissions; inspect descriptions, pricing, and locations before marking them `approved` or `rejected`.
- **Institution Directory Management:** Add and maintain participating universities, constituent colleges, and their geographical locations.
- **Amenities Master Catalog:** Maintain the standardized set of amenity tags available across the platform.
- **User Account Auditing:** Monitor platform activities and suspend fraudulent or non-compliant student/caretaker accounts.

---

## 7. Technologies and Tools

| Component | Technology / Tool | Purpose |
|---|---|---|
| **Programming Language** | Python 3.10+ | Core application logic, OOP data models, business rules, and controller logic |
| **Database Management System** | MySQL 8.0+ | Relational data persistence, schema enforcement, foreign key constraints |
| **Database Driver** | `mysql-connector-python` | Python-to-MySQL communication and parameterized SQL query execution |
| **Object-Oriented Design** | UML / Class Hierarchies | Domain modeling, structural design, and modular code organization |
| **Version Control** | Git & GitHub | Distributed version control, collaborative source code management |
| **Development Environment** | VS Code / PyCharm | Code editing, debugging, script execution |
| **Database Administration** | MySQL Workbench / CLI | Schema execution, DDL testing, query inspection |

---

## 8. System Architecture

SakaKeja follows a modular multi-tier architectural pattern, enforcing clear separation of concerns across presentation, business logic, data persistence, and storage layers:

```mermaid
flowchart TD
    subgraph Presentation_Layer [Presentation Layer]
        UI[User Interface / Frontend Views]
        CLI_GUI[Student, Caretaker & Admin Views / Dashboards]
    end

    subgraph Business_Logic_Layer [Business Logic Layer - Python OOP]
        AuthController[Authentication & Session Controller]
        ListingController[Accommodation & Search Controller]
        RequestController[Booking & Viewing Controller]
        AdminController[Review & Moderation Controller]
        
        subgraph OOP_Models [Domain Models]
            UserClass[User Base Class]
            StudentClass[Student Subclass]
            CaretakerClass[Caretaker Subclass]
            AdminClass[Admin Subclass]
            AccomClass[Accommodation Class]
            RequestClass[AccommodationRequest Class]
            InstitutionClass[Institution Class]
            AmenityClass[Amenity Class]
        end
    end

    subgraph Data_Access_Layer [Data Access Layer]
        DBConnection[Database Connector & Connection Pool]
        DAOs[Data Access Objects / Repositories]
    end

    subgraph Database_Layer [Database Layer - MySQL]
        MySQL_DB[(sakakeja Database)]
        Tables[users | institutions | accommodation | amenities | accommodation_amenities | accommodation_request | listing_reviews]
    end

    UI --> AuthController
    UI --> ListingController
    UI --> RequestController
    UI --> AdminController

    AuthController --> OOP_Models
    ListingController --> OOP_Models
    RequestController --> OOP_Models
    AdminController --> OOP_Models

    OOP_Models --> DAOs
    DAOs --> DBConnection
    DBConnection --> MySQL_DB
    MySQL_DB --- Tables
```

### Architectural Tiers:
1. **Presentation Layer:** The user-facing interface responsible for presenting data, collecting form inputs, and capturing user actions.
2. **Business Logic Layer (Python OOP):** Enforces application rules, permission boundaries, role validations, and data transformations via object-oriented domain classes.
3. **Data Access Layer:** Encapsulates raw SQL queries, parameterized statements, and database transaction lifecycles using Python's database connectivity libraries.
4. **Database Layer (MySQL):** Handles ACID-compliant relational data storage, referential integrity enforcement, and index management.

---

## 9. Database Design

The underlying relational schema is defined in [`database/sakakeja.sql`](file:///c:/dev/Saka%20Keja/database/sakakeja.sql). It is structured in 3rd Normal Form (3NF) to eliminate data redundancy and preserve integrity through explicit primary and foreign key constraints.

### 9.1 Entity-Relationship (ER) Diagram

```mermaid
erDiagram
    users ||--o{ accommodation : "manages/lists"
    users ||--o{ accommodation_request : "submits"
    users ||--o{ listing_reviews : "reviews"
    institutions ||--o{ accommodation : "associated_with"
    accommodation ||--o{ accommodation_amenities : "has"
    amenities ||--o{ accommodation_amenities : "included_in"
    accommodation ||--o{ accommodation_request : "receives"
    accommodation ||--o{ listing_reviews : "evaluated_by"

    users {
        int user_id PK
        varchar full_name
        varchar email
        varchar phone_number
        enum role "student, caretaker, admin"
        varchar password
        enum account_status "active, suspended"
        timestamp created_at
    }

    institutions {
        int institution_id PK
        varchar institution_name UK
        varchar location
        enum institution_type "university, college"
    }

    accommodation {
        int accommodation_id PK
        int user_id FK
        int institution_id FK
        varchar accommodation_name
        text description
        varchar location
        enum room_type "single, shared, studio, one_bedroom, other"
        decimal monthly_rent
        int available_rooms
        enum approval_status "pending, approved, rejected"
        timestamp created_at
    }

    amenities {
        int amenity_id PK
        varchar amenity_name UK
        varchar description
    }

    accommodation_amenities {
        int accommodation_id PK, FK
        int amenity_id PK, FK
    }

    accommodation_request {
        int request_id PK
        int user_id FK
        int accommodation_id FK
        enum request_type "booking, viewing"
        date preferred_date
        date preferred_time
        text message
        enum request_status "pending, approved, rejected, cancelled"
        timestamp created_at
    }

    listing_reviews {
        int review_id PK
        int accommodation_id FK
        int user_id FK
        enum decision "approved, rejected, removed"
        text review_notes
        timestamp reviewed_at
    }
```

### 9.2 Relational Tables and Descriptions

#### 1. `users`
Stores credentials, contact information, and role definitions for all platform users.
- `user_id` (INT, PK, AUTO_INCREMENT): Unique user identifier.
- `full_name` (VARCHAR(100), NOT NULL): Legal name of the user.
- `email` (VARCHAR(150), NOT NULL): Unique login email address.
- `phone_number` (VARCHAR(15), NOT NULL): Contact phone number.
- `role` (ENUM('student', 'caretaker', 'admin'), NOT NULL): Access control role.
- `password` (VARCHAR(15), NOT NULL): User authentication credential.
- `account_status` (ENUM('active', 'suspended'), DEFAULT 'active'): Account standing.
- `created_at` (TIMESTAMP, DEFAULT CURRENT_TIMESTAMP): Registration timestamp.

#### 2. `institutions`
Maintains the registry of accredited universities and colleges in Kenya.
- `institution_id` (INT, PK, AUTO_INCREMENT): Primary key.
- `institution_name` (VARCHAR(150), NOT NULL, UNIQUE): Official name of the institution.
- `location` (VARCHAR(150), NOT NULL): City or town of the campus.
- `institution_type` (ENUM('university', 'college'), NOT NULL): Institution classification.

#### 3. `accommodation`
Contains property listings submitted by caretakers and linked to specific institutions.
- `accommodation_id` (INT, PK, AUTO_INCREMENT): Primary key.
- `user_id` (INT, FK -> `users.user_id`): Caretaker who registered the property.
- `institution_id` (INT, FK -> `institutions.institution_id`): Nearby higher education institution.
- `accommodation_name` (VARCHAR(150), NOT NULL): Commercial or estate name of the property.
- `description` (TEXT): Overview of conditions, rules, and property details.
- `location` (VARCHAR(150), NOT NULL): Specific estate, neighborhood, or street.
- `room_type` (ENUM('single', 'shared', 'studio', 'one_bedroom', 'other'), NOT NULL): Unit style.
- `monthly_rent` (DECIMAL(10,2), NOT NULL, CHECK > 0): Rental rate per calendar month.
- `available_rooms` (INT, DEFAULT 0, CHECK >= 0): Available vacancies.
- `approval_status` (ENUM('pending', 'approved', 'rejected'), DEFAULT 'pending'): Moderation status.
- `created_at` (TIMESTAMP, DEFAULT CURRENT_TIMESTAMP): Listing timestamp.

#### 4. `amenities`
Catalog of facilities and utilities available across accommodation properties.
- `amenity_id` (INT, PK, AUTO_INCREMENT): Primary key.
- `amenity_name` (VARCHAR(100), NOT NULL, UNIQUE): Amenity title (e.g., "Wi-Fi", "Borehole Water").
- `description` (VARCHAR(255)): Additional notes on service availability.

#### 5. `accommodation_amenities`
Associative junction table modeling the Many-to-Many ($M:N$) relationship between `accommodation` and `amenities`.
- `accommodation_id` (INT, FK -> `accommodation.accommodation_id`): Compound primary key part 1.
- `amenity_id` (INT, FK -> `amenities.amenity_id`): Compound primary key part 2.

#### 6. `accommodation_request`
Records booking reservations and viewing appointment requests submitted by students to caretakers.
- `request_id` (INT, PK, AUTO_INCREMENT): Primary key.
- `user_id` (INT, FK -> `users.user_id`): Student requesting the accommodation.
- `accommodation_id` (INT, FK -> `accommodation.accommodation_id`): Requested property.
- `request_type` (ENUM('booking', 'viewing'), NOT NULL): Nature of the request.
- `preferred_date` (DATE): Requested date for viewing or move-in.
- `preferred_time` (DATE): Recorded schedule time preference.
- `message` (TEXT): Student inquiry notes or special requests.
- `request_status` (ENUM('pending', 'approved', 'rejected', 'cancelled'), NOT NULL): Request state.
- `created_at` (TIMESTAMP, DEFAULT CURRENT_TIMESTAMP): Submission timestamp.

#### 7. `listing_reviews`
Maintains an audit log of administrative decisions regarding property approval, rejection, or removal.
- `review_id` (INT, PK, AUTO_INCREMENT): Primary key.
- `accommodation_id` (INT, FK -> `accommodation.accommodation_id`): Reviewed listing.
- `user_id` (INT, FK -> `users.user_id`): Administrator who conducted the review.
- `decision` (ENUM('approved', 'rejected', 'removed'), NOT NULL): Official verdict.
- `review_notes` (TEXT): Administrative reasoning or recommendations for the caretaker.
- `reviewed_at` (TIMESTAMP, DEFAULT CURRENT_TIMESTAMP): Review timestamp.

---

## 10. Python Object-Oriented Programming Approach

*(Note: This section outlines the architectural OOP design to be implemented in the upcoming Python backend milestone.)*

The core application logic will be constructed in Python, directly applying fundamental Object-Oriented Programming principles taught in the **OOP1** course.

### 10.1 Planned Class Hierarchy (UML Design)

```mermaid
classDiagram
    class User {
        -int _user_id
        -str _full_name
        -str _email
        -str _phone_number
        -str _role
        -str _account_status
        +login(password) bool
        +logout() void
        +update_profile(name, phone) void
        +get_role() str
        +display_dashboard()* void
    }

    class Student {
        +search_accommodations(institution_id, max_rent) list
        +view_accommodation_details(accommodation_id) dict
        +submit_request(accommodation_id, request_type, date, message) bool
        +view_my_requests() list
        +cancel_request(request_id) bool
        +display_dashboard() void
    }

    class Caretaker {
        +create_accommodation(name, institution_id, room_type, rent, rooms) int
        +update_accommodation(accommodation_id, **kwargs) bool
        +manage_amenities(accommodation_id, amenity_ids) void
        +view_incoming_requests() list
        +update_request_status(request_id, status) bool
        +display_dashboard() void
    }

    class Admin {
        +review_listing(accommodation_id, decision, notes) bool
        +add_institution(name, location, inst_type) int
        +add_amenity(name, description) int
        +suspend_user(user_id) bool
        +generate_system_report() dict
        +display_dashboard() void
    }

    class Accommodation {
        -int _accommodation_id
        -int _caretaker_id
        -int _institution_id
        -str _accommodation_name
        -str _location
        -str _room_type
        -float _monthly_rent
        -int _available_rooms
        -str _approval_status
        +is_available() bool
        +decrement_room() void
        +increment_room() void
        +get_summary() dict
    }

    class AccommodationRequest {
        -int _request_id
        -int _student_id
        -int _accommodation_id
        -str _request_type
        -str _preferred_date
        -str _status
        +approve() void
        +reject() void
        +cancel() void
    }

    class DatabaseManager {
        -str _host
        -str _user
        -str _password
        -str _database
        -object _connection
        +get_connection() object
        +execute_query(query, params) list
        +execute_non_query(query, params) int
        +close() void
    }

    User <|-- Student : Inheritance
    User <|-- Caretaker : Inheritance
    User <|-- Admin : Inheritance
    Student --> AccommodationRequest : creates
    Caretaker --> Accommodation : manages
    Admin --> Accommodation : audits
    Accommodation --> AccommodationRequest : receives
```

### 10.2 OOP Principles Implementation Strategy

#### 1. Encapsulation
- Sensitive instance attributes (such as `_password`, `_account_status`, and internal database keys) are protected using Python's attribute prefix conventions (`_variable` or `__variable`).
- Data integrity is enforced via public getter and setter methods or `@property` decorators with explicit validation (e.g., verifying that `monthly_rent > 0` and `available_rooms >= 0`).
- The `DatabaseManager` class encapsulates database connection strings, credentials, and cursor lifecycles, ensuring business logic components do not handle raw connection state directly.

#### 2. Inheritance
- A generalized base class `User` encapsulates shared attributes (`user_id`, `full_name`, `email`, `phone_number`, `created_at`) and universal actions (`login()`, `logout()`, `update_profile()`).
- Derived classes (`Student`, `Caretaker`, `Admin`) extend `User`, inheriting foundational behaviors while introducing role-specific operations without code duplication.

#### 3. Polymorphism
- The abstract or base method `display_dashboard()` declared on `User` is overridden by each child class (`Student`, `Caretaker`, `Admin`) to render role-appropriate navigation options and analytical metrics.
- Generic collections of `User` objects can be processed dynamically at runtime, with Python dispatching the appropriate subclass method implementation.

#### 4. Abstraction & Modularity
- High-level controllers interact with abstract operations (e.g., `request_service.create_booking(...)`) rather than constructing low-level SQL queries inside presentation classes.
- Database access is separated into Data Access Objects (DAOs), creating a decoupled, maintainable codebase that isolates database driver changes from business rules.

---

## 11. Frontend Overview

*(Note: The frontend interface is planned for development in subsequent milestones.)*

The frontend layer serves as the user's primary interface to SakaKeja. It is designed to expose intuitive, accessible, and responsive user flows that translate student and caretaker requirements into backend actions:

- **Authentication Interface:** Clean sign-in and sign-up dialogs with input validation (email format checks, password length verification, phone number formatting).
- **Student Exploration Portal:** Search bars, dropdown filters for institution selection and room categories, pricing range sliders, and card-based property displays detailing rent and available vacancies.
- **Listing & Property Modal:** Detailed accommodation view featuring full property descriptions, mapped campus proximity, and categorized amenity badges.
- **Request Submission Forms:** Interactive forms allowing students to select preferred viewing dates and compose messages to caretakers.
- **Caretaker Management Dashboard:** A centralized portal for landlords to add new properties, toggle room counts, and review incoming student booking and viewing inquiries.
- **Administrative Portal:** A moderation interface displaying pending listings alongside approval, rejection, and removal controls.

The frontend will be integrated with the Python backend through structured controller functions and service layers upon completion of the backend milestone.

---

## 12. Project Directory Structure

The project follows a standard multi-tier structure to isolate database scripts, backend logic, and frontend components:

```
SakaKeja/
├── README.md                           # Comprehensive project documentation
├── .gitignore                          # Git ignore configuration
├── database/                           # Database scripts and schemas
│   └── sakakeja.sql                    # MySQL schema definition script
├── backend/                            # Python application files (Planned)
│   ├── main.py                         # Application entry point
│   ├── config.py                       # Database connection configuration
│   ├── db/
│   │   ├── __init__.py
│   │   └── connection.py               # Database connection manager
│   ├── models/                         # Object-Oriented domain models
│   │   ├── __init__.py
│   │   ├── user.py                     # User base class
│   │   ├── student.py                  # Student derived class
│   │   ├── caretaker.py                # Caretaker derived class
│   │   ├── admin.py                    # Administrator derived class
│   │   ├── accommodation.py            # Accommodation listing class
│   │   ├── request.py                  # AccommodationRequest class
│   │   └── institution.py              # Institution and Amenity classes
│   └── controllers/                    # Business logic and query handlers
│       ├── __init__.py
│       ├── auth_controller.py          # Authentication handlers
│       ├── listing_controller.py       # Listing management handlers
│       └── request_controller.py       # Booking/viewing request handlers
└── frontend/                           # Frontend interface files (Planned)
    └── [Interface components - future development]
```

---

## 13. Database Installation and Setup

### 13.1 Prerequisites
- **MySQL Server 8.0+** installed and running on your system.
- **MySQL Command Line Client** or **MySQL Workbench**.
- A user account with database creation privileges (e.g., `root`).

### 13.2 Installation Steps

#### Option A: Using the MySQL Command Line Client (Recommended)

1. **Clone the Repository:**
   ```bash
   git clone https://github.com/chillyreward/Sakakeja.git
   cd Sakakeja
   ```

2. **Log into MySQL Server:**
   ```bash
   mysql -u root -p
   ```

3. **Create the Database:**
   ```sql
   CREATE DATABASE IF NOT EXISTS sakakeja;
   EXIT;
   ```

4. **Import the Database Schema:**
   Import the SQL script located in the `database` folder:
   ```bash
   mysql -u root -p sakakeja < database/sakakeja.sql
   ```

5. **Verify Database Setup:**
   Log back into MySQL and inspect the generated tables:
   ```bash
   mysql -u root -p
   ```
   ```sql
   USE sakakeja;
   SHOW TABLES;
   ```
   *Expected Output (7 tables):*
   ```
   +--------------------------+
   | Tables_in_sakakeja       |
   +--------------------------+
   | accommodation            |
   | accommodation_amenities  |
   | accommodation_request    |
   | amenities                |
   | institutions             |
   | listing_reviews          |
   | users                    |
   +--------------------------+
   7 rows in set
   ```

#### Option B: Using MySQL Workbench

1. Launch **MySQL Workbench** and connect to your local MySQL instance.
2. Go to **File -> Open SQL Script...** and select `database/sakakeja.sql`.
3. If the database does not exist, execute `CREATE DATABASE IF NOT EXISTS sakakeja;` at the top of the editor.
4. Click the **Execute (Lightning icon)** button to execute the full script.
5. In the **Schemas** navigator tab, right-click, select **Refresh All**, and verify all 7 tables under the `sakakeja` schema.

---

## 14. Running the Application

### Current Execution Context
The project is currently at **Milestone 1 (Database & Architectural Specification)**. The relational database schema is established, verified, and ready for connection. The Python backend and user interface will be developed during the upcoming project phases.

### Planned Execution Workflow (Upon Backend Implementation)

1. **Set Up Python Virtual Environment:**
   ```bash
   python -m venv venv
   # On Windows:
   .\venv\Scripts\activate
   # On macOS/Linux:
   source venv/bin/activate
   ```

2. **Install Required Python Dependencies:**
   ```bash
   pip install mysql-connector-python
   ```

3. **Configure Database Credentials:**
   Update the database configuration file (e.g., `backend/config.py` or `.env`) with your local MySQL credentials:
   ```python
   DB_HOST = "localhost"
   DB_USER = "root"
   DB_PASSWORD = "your_mysql_password"
   DB_NAME = "sakakeja"
   ```

4. **Launch the Application:**
   ```bash
   python backend/main.py
   ```

---

## 15. Group Members

This project is collaboratively developed for the **Object-Oriented Programming 1 (OOP1)** course unit by the following team members:

- **Roy Kiago**
- **Ben Adem**
- **Mutethya Nzioma**
- **Lenny Kidavi**

---

## 16. Current Development Status

| Milestone / Component | Status | Description |
|---|---|---|
| **Problem Definition & Scope** | Completed | Project scope, objectives, and domain requirements defined |
| **Database Modeling & DDL Scripts** | Completed | 3NF relational schema designed and stored in `database/sakakeja.sql` |
| **Git Repository & Documentation** | Completed | GitHub repository initialized with comprehensive README documentation |
| **Python Domain Model Design** | In Progress | Class diagrams and OOP inheritance hierarchies specified |
| **Backend Implementation** | Planned | Python models, database connection layer, and business logic |
| **Frontend Interface** | Planned | Interactive user interface development and backend integration |
| **System Testing & Evaluation** | Planned | Unit testing, integration validation, and academic presentation |

---

## 17. Future Improvements

As SakaKeja evolves beyond the academic OOP1 requirements, the following feature enhancements are planned:

1. **Automated Mobile Money Integration (M-Pesa Daraja API):** Incorporate direct STK Push functionality allowing students to disburse booking deposits and monthly rent payments securely.
2. **Interactive Geolocation & Campus Mapping:** Integrate map-based APIs (such as OpenStreetMap or Google Maps) to compute exact walking distances between student accommodations and campus lecture halls.
3. **In-App Messaging System:** Provide real-time chat between students and property caretakers to discuss viewing logistics without sharing personal phone numbers.
4. **Peer Review & Rating System:** Enable verified student tenants to leave star ratings and reviews regarding water availability, security, and landlord responsiveness.
5. **Automated SMS & Email Alerts:** Implement background notifications notifying students when their booking request is accepted, and notifying caretakers when room vacancies are requested.
6. **Password Hashing & Role-Based Token Security:** Transition plain credentials to cryptographic hashing algorithms (e.g., `bcrypt` / `argon2`) with session management.

---

*Developed as part of the Object-Oriented Programming 1 (OOP1) Curriculum.*
