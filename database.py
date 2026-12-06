
import sqlite3
import hashlib
import os

DB_NAME = "ecotrail.db"


# Database connection
def connect_db():
    return sqlite3.connect(DB_NAME)


# Password hashing
def hash_password(password):
    salt = os.urandom(16)

    hashed = hashlib.pbkdf2_hmac(
        "sha256",
        password.encode(),
        salt,
        100000
    )

    return salt.hex() + ":" + hashed.hex()


# Create database tables
def create_tables():

    conn = connect_db()
    cursor = conn.cursor()

    

    # Existing Users table
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS users (
            user_id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT NOT NULL,
            email TEXT UNIQUE NOT NULL,
            password TEXT NOT NULL
        )
    """)


    # Add role column if it does not already exist
    cursor.execute("PRAGMA table_info(users)")
    columns = [row[1] for row in cursor.fetchall()]

    if "role" not in columns:
        cursor.execute("""
            ALTER TABLE users
            ADD COLUMN role TEXT NOT NULL DEFAULT 'user'
        """)


    # New Destinations table
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS destinations (
            destination_id INTEGER PRIMARY KEY AUTOINCREMENT,
            destination_name TEXT NOT NULL,
            location TEXT NOT NULL,
            description TEXT NOT NULL,
            attractions TEXT NOT NULL,
            estimated_cost REAL NOT NULL
        )
    """)


    # Add admin_id column if it does not already exist
    cursor.execute("PRAGMA table_info(destinations)")
    columns = [column[1] for column in cursor.fetchall()]

    if "admin_id" not in columns:
        cursor.execute("""
            ALTER TABLE destinations
            ADD COLUMN admin_id INTEGER
        """)


    # Insert sample destinations only once
    cursor.execute("SELECT COUNT(*) FROM destinations")

    if cursor.fetchone()[0] == 0:

        destinations = [
            (
                "Jim Corbett National Park",
                "Uttarakhand",
                "A famous wildlife and nature destination.",
                "Wildlife Safari, Forest, Bird Watching",
                3000
            ),
            (
                "Valley of Flowers",
                "Uttarakhand",
                "A beautiful Himalayan valley known for flowers.",
                "Trekking, Photography, Nature Exploration",
                2500
            ),
            (
                "Periyar National Park",
                "Kerala",
                "A nature reserve famous for its wildlife and forests.",
                "Boat Safari, Wildlife, Nature Walk",
                3500
            ),
            (
                "Kaziranga National Park",
                "Assam",
                "A famous natural habitat of the one-horned rhinoceros.",
                "Wildlife Safari, Bird Watching",
                4000
            ),
            (
                "Wayanad",
                "Kerala",
                "A scenic destination with forests and waterfalls.",
                "Trekking, Waterfalls, Camping",
                3000
            )
        ]

        cursor.executemany("""
            INSERT INTO destinations
            (destination_name, location, description,
             attractions, estimated_cost)
            VALUES (?, ?, ?, ?, ?)
        """, destinations)

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS bookings (
            booking_id INTEGER PRIMARY KEY AUTOINCREMENT,
            user_id INTEGER NOT NULL,
            destination_id INTEGER NOT NULL,
            travel_date TEXT NOT NULL,
            number_of_people INTEGER NOT NULL,
            total_cost REAL NOT NULL,
            booking_status TEXT DEFAULT 'Confirmed',
            FOREIGN KEY (user_id) REFERENCES users(user_id),
            FOREIGN KEY (destination_id)
                REFERENCES destinations(destination_id)
        )
    """)


    cursor.execute("""
        CREATE TABLE IF NOT EXISTS tour_enquiries (
            enquiry_id INTEGER PRIMARY KEY AUTOINCREMENT,
            user_id INTEGER NOT NULL,
            destination_id INTEGER NOT NULL,
            message TEXT NOT NULL,
            enquiry_status TEXT DEFAULT 'Pending',
            FOREIGN KEY (user_id) REFERENCES users(user_id),
            FOREIGN KEY (destination_id) REFERENCES destinations(destination_id)
            )
        """
    )

    cursor.execute("PRAGMA table_info(tour_enquiries)")
    columns = [column[1] for column in cursor.fetchall()]

    if "admin_response" not in columns:
        cursor.execute("""
        ALTER TABLE tour_enquiries
        ADD COLUMN admin_response TEXT
        """)
    
    conn.commit()
    conn.close()


# Register user

def register_user(name, email, password, role="user"):

    conn = connect_db()
    cursor = conn.cursor()

    try:
        if role not in ("user", "admin"):
            return False

        cursor.execute("""
            INSERT INTO users (name, email, password, role)
            VALUES (?, ?, ?, ?)
        """, (
            name,
            email,
            hash_password(password),
            role
        ))

        conn.commit()
        return True

    except sqlite3.IntegrityError:
        return False

    finally:
        conn.close()



# Login verification

def login_user(email, password):
    conn = connect_db()
    cursor = conn.cursor()

    cursor.execute(
        "SELECT user_id, name, password, role FROM users WHERE email = ?",
        (email,)
    )

    user = cursor.fetchone()
    conn.close()

    if user:
        stored_password = user[2]
        salt, stored_hash = stored_password.split(":")
        import hashlib

        new_hash = hashlib.pbkdf2_hmac(
            "sha256",
            password.encode(),
            bytes.fromhex(salt),
            100000
        ).hex()

        if new_hash == stored_hash:
            return user[0], user[1], user[3]

    return None


# Get all destinations
def get_destinations():

    conn = connect_db()
    cursor = conn.cursor()

    cursor.execute("""
        SELECT destination_id, destination_name, location
        FROM destinations
        ORDER BY destination_name
    """)

    records = cursor.fetchall()
    conn.close()

    return records


# Get destination details
def get_destination_details(destination_id):

    conn = connect_db()
    cursor = conn.cursor()

    cursor.execute("""
        SELECT destination_name, location,
               description, attractions, estimated_cost
        FROM destinations
        WHERE destination_id = ?
    """, (destination_id,))

    destination = cursor.fetchone()
    conn.close()

    return destination


if __name__ == "__main__":
    create_tables()
    print("EcoTrail database updated successfully!")


def create_admin():
    conn = connect_db()
    cursor = conn.cursor()

    cursor.execute(
        "SELECT user_id FROM users WHERE email = ?",
        ("admin@ecotrail.com",)
    )

    admin = cursor.fetchone()

    if admin is None:
        cursor.execute("""
            INSERT INTO users (name, email, password, role)
            VALUES (?, ?, ?, ?)
        """, (
            "Admin",
            "admin@ecotrail.com",
            hash_password("Admin@123"),
            "admin"
        ))
        conn.commit()

    conn.close()


def add_tour_enquiry(user_id, destination_id, message):

    conn = connect_db()
    cursor = conn.cursor()

    cursor.execute("""
        INSERT INTO tour_enquiries
        (user_id, destination_id, message)
        VALUES (?, ?, ?)
    """, (user_id, destination_id, message))

    conn.commit()
    conn.close()


def get_admin_enquiries(admin_id):

    conn = connect_db()
    cursor = conn.cursor()

    cursor.execute("""
        SELECT
            e.enquiry_id,
            u.name,
            d.destination_name,
            e.message,
            e.enquiry_status
        FROM tour_enquiries e
        JOIN users u ON e.user_id = u.user_id
        JOIN destinations d
            ON e.destination_id = d.destination_id
        WHERE d.admin_id = ?
        ORDER BY e.enquiry_id DESC
    """, (admin_id,))

    enquiries = cursor.fetchall()
    conn.close()

    return enquiries


def update_enquiry_response(enquiry_id, response):

    conn = connect_db()
    cursor = conn.cursor()

    cursor.execute("""
        UPDATE tour_enquiries
        SET admin_response = ?,
            enquiry_status = 'Responded'
        WHERE enquiry_id = ?
    """, (response, enquiry_id))

    conn.commit()
    conn.close()


def get_user_enquiries(user_id):

    conn = connect_db()
    cursor = conn.cursor()

    cursor.execute("""
        SELECT
            d.destination_name,
            e.message,
            e.admin_response,
            e.enquiry_status
        FROM tour_enquiries e
        JOIN destinations d
            ON e.destination_id = d.destination_id
        WHERE e.user_id = ?
        ORDER BY e.enquiry_id DESC
    """, (user_id,))

    enquiries = cursor.fetchall()
    conn.close()

    return enquiries


# Get User Profile
def get_user_profile(user_id):

    conn = connect_db()
    cursor = conn.cursor()

    cursor.execute("""
        SELECT name, email
        FROM users
        WHERE user_id = ?
    """, (user_id,))

    profile = cursor.fetchone()
    conn.close()

    return profile


# Update User Profile
def update_user_profile(user_id, name, email):

    conn = connect_db()
    cursor = conn.cursor()

    try:
        cursor.execute("""
            UPDATE users
            SET name = ?, email = ?
            WHERE user_id = ?
        """, (name, email, user_id))

        conn.commit()
        return cursor.rowcount > 0

    except sqlite3.IntegrityError:
        return False

    finally:
        conn.close()


# Change User Password
def update_user_password(user_id, new_password):

    conn = connect_db()
    cursor = conn.cursor()

    try:
        cursor.execute("""
            UPDATE users
            SET password = ?
            WHERE user_id = ?
        """, (hash_password(new_password), user_id))

        conn.commit()
        return cursor.rowcount > 0

    finally:
        conn.close()
