import sqlite3


def main():
    conn = sqlite3.connect("pets.db")
    cur = conn.cursor()

    while True:
        user_input = input("Enter a person's ID number (-1 to exit): ").strip()

        try:
            person_id = int(user_input)
        except ValueError:
            print("Please enter a valid integer ID.")
            continue

        if person_id == -1:
            break

        cur.execute("SELECT first_name, last_name, age FROM person WHERE id = ?", (person_id,))
        person = cur.fetchone()

        if person is None:
            print("Error: person not found.")
            continue

        first_name, last_name, age = person
        print(f"{first_name} {last_name}, {age} years old")

        cur.execute("""
            SELECT pet.name, pet.breed, pet.age, pet.dead
            FROM pet
            JOIN person_pet ON pet.id = person_pet.pet_id
            WHERE person_pet.person_id = ?
        """, (person_id,))

        pets = cur.fetchall()

        if not pets:
            print(f"{first_name} {last_name} does not own any pets.")
        else:
            for pet_name, breed, pet_age, dead in pets:
                status = "deceased" if dead == 1 else "alive"
                print(f"{first_name} {last_name} owned {pet_name}, a {breed}, that was {pet_age} years old ({status}).")

    conn.close()


if __name__ == "__main__":
    main()