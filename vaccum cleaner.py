
def vacuum_cleaner():
    rooms = {'A': 'Dirty', 'B': 'Dirty'}
    location = 'A'

    while 'Dirty' in rooms.values():
        print("\nVacuum Cleaner is in Room", location)

        if rooms[location] == 'Dirty':
            print("Room", location, "is Dirty. Cleaning...")
            rooms[location] = 'Clean'
            print("Room", location, "is now Clean.")
        else:
            print("Room", location, "is already Clean.")

        if location == 'A':
            print("Moving Right to Room B")
            location = 'B'
        else:
            print("Moving Left to Room A")
            location = 'A'

    print("\nAll rooms are clean!")
    print("Final State:", rooms)

vacuum_cleaner()