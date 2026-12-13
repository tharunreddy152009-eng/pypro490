from ranking import load_records, show_top_5


def show_all():
    records = load_records()
    print("\nAll Courier Records:")
    for item in records:
        print(item[0], "|", item[1], "|", item[2],"|",item[3])

while True:
    print("--- Courier Menu ---")
    print("1. Show Top 5 Destination Cities")
    print("2. View All Records")
    print("3. Exit")

    choice = input("Enter choice: ")

    if choice == "1":
        show_top_5()
    elif choice == "2":
        show_all()
    elif choice == "3":
        print("Exiting...")
        break
    else:
        print("Invalid choice. Try again.")