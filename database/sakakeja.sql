USE sakakeja;

CREATE TABLE users (
    user_id INT AUTO_INCREMENT PRIMARY KEY,

    full_name VARCHAR(100) NOT NULL,

    email VARCHAR(150) NOT NULL,

    phone_number VARCHAR(15) NOT NULL,

    role ENUM('student', 'caretaker', 'admin')
        NOT NULL,

    password VARCHAR(15) NOT NULL,

    account_status ENUM('active', 'suspended')
        DEFAULT 'active',

    created_at TIMESTAMP
        DEFAULT CURRENT_TIMESTAMP
);


CREATE TABLE institutions (
    institution_id INT AUTO_INCREMENT PRIMARY KEY,

    institution_name VARCHAR(150)
        NOT NULL UNIQUE,

    location VARCHAR(150) NOT NULL,

    institution_type ENUM('university', 'college')
        NOT NULL
);

CREATE TABLE accommodation (
    accommodation_id INT AUTO_INCREMENT PRIMARY KEY,

    user_id INT NOT NULL,

    institution_id INT NOT NULL,

    accommodation_name VARCHAR(150) NOT NULL,

    description TEXT NULL,

    location VARCHAR(150) NOT NULL,

    room_type ENUM(
        'single',
        'shared',
        'studio',
        'one_bedroom',
        'other'
    ) NOT NULL,

    monthly_rent DECIMAL(10,2) NOT NULL,

    available_rooms INT DEFAULT 0,

    approval_status ENUM(
        'pending',
        'approved',
        'rejected'
    ) DEFAULT 'pending',

    created_at TIMESTAMP
        DEFAULT CURRENT_TIMESTAMP,

    CONSTRAINT fk_accommodation_user
        FOREIGN KEY (user_id)
        REFERENCES users(user_id),

    CONSTRAINT fk_accommodation_institution
        FOREIGN KEY (institution_id)
        REFERENCES institutions(institution_id),

    CHECK (monthly_rent > 0),

    CHECK (available_rooms >= 0)
);


CREATE TABLE amenities (
    amenity_id INT AUTO_INCREMENT PRIMARY KEY,

    amenity_name VARCHAR(100)
        NOT NULL UNIQUE,

    description VARCHAR(255) NULL
);


CREATE TABLE accommodation_amenities (

    accommodation_id INT NOT NULL,

    amenity_id INT NOT NULL,

    PRIMARY KEY (
        accommodation_id,
        amenity_id
    ),

    FOREIGN KEY (accommodation_id)
        REFERENCES accommodation(accommodation_id),

    FOREIGN KEY (amenity_id)
        REFERENCES amenities(amenity_id)
);


CREATE TABLE accommodation_request (

    request_id INT AUTO_INCREMENT PRIMARY KEY,

    user_id INT NOT NULL,

    accommodation_id INT NOT NULL,

    request_type ENUM(
        'booking',
        'viewing'
    ) NOT NULL,

    preferred_date DATE NULL,

    preferred_time DATE NULL,

    message TEXT NULL,

    request_status ENUM(
        'pending',
        'approved',
        'rejected',
        'cancelled'
    ) NOT NULL,

    created_at TIMESTAMP
        DEFAULT CURRENT_TIMESTAMP,

    FOREIGN KEY (user_id)
        REFERENCES users(user_id),

    FOREIGN KEY (accommodation_id)
        REFERENCES accommodation(accommodation_id)
);

CREATE TABLE listing_reviews (

    review_id INT AUTO_INCREMENT PRIMARY KEY,

    accommodation_id INT NOT NULL,

    user_id INT NOT NULL,

    decision ENUM(
        'approved',
        'rejected',
        'removed'
    ) NOT NULL,

    review_notes TEXT NULL,

    reviewed_at TIMESTAMP
        DEFAULT CURRENT_TIMESTAMP,

    FOREIGN KEY (accommodation_id)
        REFERENCES accommodation(accommodation_id),

    FOREIGN KEY (user_id)
        REFERENCES users(user_id)
);


