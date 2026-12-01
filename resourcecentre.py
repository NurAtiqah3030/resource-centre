
# ============================================================
# Resource Centre System
# ============================================================

MENU_MIN = 0
MENU_MAX = 5
TYPE_CAMERA = 1
TYPE_LAPTOP = 2
AVAILABLE = "Yes"
LOANED = "No"

cameras = [
    ["C001", "Nikon COOLPIX L32", AVAILABLE, ""],
    ["C002", "Canon PowerShot A4000 IS", AVAILABLE, ""],
    ["C003", "Olympus TG-6 Tough", AVAILABLE, ""],
]

laptops = [
    ["L001", "Lenovo Yoga Pro 7", AVAILABLE, ""],
    ["L002", "ASUS Vivobook", AVAILABLE, ""],
    ["L003", "HP Pavilion Plus 14", AVAILABLE, ""],
]


def count_available(items):
    count = 0
    for item in items:
        if item[2] == AVAILABLE:
            count = count + 1
    return count


def menu():
    while True:
        print("\n==============================================")
        print("RESOURCE CENTRE SYSTEM:")
        print("1. Add item")
        print("2. Display available items")
        print("3. Loan item")
        print("4. Return item")
        print("5. Show how many items are available")
        print("0. Quit")

        choice = input("Enter your choice > ")

        if choice.isdigit() and MENU_MIN <= int(choice) <= MENU_MAX:
            return int(choice)
        else:
            print("Invalid choice, please enter again.")


def go():

    while True:

        choice = menu()

        if choice == MENU_MIN:
            print("Good bye.")
            break

        elif choice == 1:
            print("\n==============================================")
            print("Add an item")
            print("==============================================")
            print("1. Digital Camera")
            print("2. Laptop")

            item_type = input("Enter option to select item type > ")

            if item_type == str(TYPE_CAMERA):
                tag = input("Enter asset tag > ")
                desc = input("Enter description > ")
                cameras.append([tag, desc, AVAILABLE, ""])
                print("Digital camera added.")

            elif item_type == str(TYPE_LAPTOP):
                tag = input("Enter asset tag > ")
                desc = input("Enter description > ")
                laptops.append([tag, desc, AVAILABLE, ""])
                print("Laptop added.")

            else:
                print("Invalid item type.")

        elif choice == 2:
            print("\n==============================================")
            print("Display available items")
            print("==============================================")

            print("\nDigital Cameras:")
            for item in cameras:
                if item[2] == AVAILABLE:
                    print(item[0], item[1])

            print("\nLaptops:")
            for item in laptops:
                if item[2] == AVAILABLE:
                    print(item[0], item[1])

        elif choice == 3:
            print("\n==============================================")
            print("Loan an item")
            print("==============================================")
            print("1. Digital Camera")
            print("2. Laptop")

            item_type = input("Enter option to select item type > ")

            if item_type == str(TYPE_CAMERA):
                for item in cameras:
                    if item[2] == AVAILABLE:
                        print(item[0], item[1])

                tag = input("Enter asset tag > ")
                due_date = input("Enter due date > ")

                found = False
                for item in cameras:
                    if item[0] == tag and item[2] == AVAILABLE:
                        item[2] = LOANED
                        item[3] = due_date
                        print("Camera", tag, "loaned out.")
                        found = True

                if not found:
                    print("Camera not found or already loaned out.")

            elif item_type == str(TYPE_LAPTOP):
                for item in laptops:
                    if item[2] == AVAILABLE:
                        print(item[0], item[1])

                tag = input("Enter asset tag > ")
                due_date = input("Enter due date > ")

                found = False
                for item in laptops:
                    if item[0] == tag and item[2] == AVAILABLE:
                        item[2] = LOANED
                        item[3] = due_date
                        print("Laptop", tag, "loaned out.")
                        found = True

                if not found:
                    print("Laptop not found or already loaned out.")

            else:
                print("Invalid item type.")

        elif choice == 4:
            print("\n==============================================")
            print("Return an item")
            print("==============================================")
            print("1. Digital Camera")
            print("2. Laptop")

            item_type = input("Enter option to select item type > ")

            if item_type == str(TYPE_CAMERA):
                tag = input("Enter asset tag > ")

                found = False
                for item in cameras:
                    if item[0] == tag and item[2] == LOANED:
                        item[2] = AVAILABLE
                        item[3] = ""
                        print("Camera", tag, "returned.")
                        found = True

                if not found:
                    print("Camera not found or is not on loan.")

            elif item_type == str(TYPE_LAPTOP):
                tag = input("Enter asset tag > ")

                found = False
                for item in laptops:
                    if item[0] == tag and item[2] == LOANED:
                        item[2] = AVAILABLE
                        item[3] = ""
                        print("Laptop", tag, "returned.")
                        found = True

                if not found:
                    print("Laptop not found or is not on loan.")

            else:
                print("Invalid item type.")

        elif choice == 5:
            print("\n==============================================")
            print("Available Items Count")
            print("==============================================")

            print("Cameras available:", count_available(cameras))
            print("Laptops available:", count_available(laptops))
            print("Total available:", count_available(cameras) + count_available(laptops))

            input("\nPress Enter to return to the main menu...")


# ============================================================
# Start the program
# ============================================================

go()
