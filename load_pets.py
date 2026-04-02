import sqlite3


def main():
    # connect to database (this will create pets.db)
    conn = sqlite3.connect("pets.db")
    cur = conn.cursor()

    # create tables
    cur.execute("""
        CREATE TABLE IF NOT EXISTS person (
            id INTEGER PRIMARY KEY,
            first_name TEXT,
            last_name TEXT,
            age INTEGER
        )
    """)

    cur.execute("""
        CREATE TABLE IF NOT EXISTS pet (
            id INTEGER PRIMARY KEY,
            name TEXT,
            breed TEXT,
            age INTEGER,
            dead INTEGER
        )
    """)

    cur.execute("""
        CREATE TABLE IF NOT EXISTS person_pet (
            person_id INTEGER,
            pet_id INTEGER
        )
    """)

    # clear tables (so you can run multiple times safely)
    cur.execute("DELETE FROM person_pet")
    cur.execute("DELETE FROM person")
    cur.execute("DELETE FROM pet")

    # insert people
    people = [
        (1, 'James', 'Smith', 41),
        (2, 'Diana', 'Greene', 23),
        (3, 'Sara', 'White', 27),
        (4, 'William', 'Gibson', 23)
    ]

    # insert pets
    pets = [
        (1, 'Rusty', 'Dalmation', 4, 1),
        (2, 'Bella', 'Alaskan Malamute', 3, 0),
        (3, 'Max', 'Cocker Spaniel', 1, 0),
        (4, 'Rocky', 'Beagle', 7, 0),
        (5, 'Rufus', 'Cocker Spaniel', 1, 0),
        (6, 'Spot', 'Bloodhound', 2, 1)
    ]

    # insert relationships
    person_pet = [
        (1, 1),
        (1, 2),
        (2, 3),
        (2, 4),
        (3, 5),
        (4, 6)
    ]

    # execute inserts
    cur.executemany("INSERT INTO person VALUES (?, ?, ?, ?)", people)
    cur.executemany("INSERT INTO pet VALUES (?, ?, ?, ?, ?)", pets)
    cur.executemany("INSERT INTO person_pet VALUES (?, ?)", person_pet)

    conn.commit()
    conn.close()

    print("pets.db created and data loaded successfully.")


if __name__ == "__main__":
    main()