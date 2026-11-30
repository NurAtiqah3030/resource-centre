
# ============================================================
# Resource Centre System
# ============================================================

c = [
    ["C001", "Nikon COOLPIX L32", "Yes", ""],
    ["C002", "Canon PowerShot A4000 IS", "Yes", ""],
    ["C003", "Olympus TG-6 Tough", "Yes", ""],
]

l = [
    ["L001", "Lenovo Yoga Pro 7", "Yes", ""],
    ["L002", "ASUS Vivobook", "Yes", ""],
    ["L003", "HP Pavilion Plus 14", "Yes", ""],
]


def count_available(items):
    count = 0
    for item in items:
        if item[2] == "Yes":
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

        if choice in ["0", "1", "2", "3", "4", "5"]:
            return int(choice)
        else:
            print("Invalid choice, please enter again.")


def go():

    while True:

        x = menu()

        if x == 0:
            print("Good bye.")
            break

        elif x == 1:
            print("\n==============================================")
            print("Add an item")
            print("==============================================")
            print("1. Digital Camera")
            print("2. Laptop")

            t = input("Enter option to select item type > ")

            if t == "1":
                tag = input("Enter asset tag > ")
                desc = input("Enter description > ")
                c.append([tag, desc, "Yes", ""])
                print("Digital camera added.")

            elif t == "2":
                tag = input("Enter asset tag > ")
                desc = input("Enter description > ")
                l.append([tag, desc, "Yes", ""])
                print("Laptop added.")

            else:
                print("Invalid item type.")

        elif x == 2:
            print("\n==============================================")
            print("Display available items")
            print("==============================================")

            print("\nDigital Cameras:")
            for i in c:
                if i[2] == "Yes":
                    print(i[0], i[1])

            print("\nLaptops:")
            for i in l:
                if i[2] == "Yes":
                    print(i[0], i[1])

        elif x == 3:
            print("\n==============================================")
            print("Loan an item")
            print("==============================================")
            print("1. Digital Camera")
            print("2. Laptop")

            t = input("Enter option to select item type > ")

            if t == "1":
                for i in c:
                    if i[2] == "Yes":
                        print(i[0], i[1])

                tag = input("Enter asset tag > ")
                d = input("Enter due date > ")

                found = False
                for i in c:
                    if i[0] == tag and i[2] == "Yes":
                        i[2] = "No"
                        i[3] = d
                        print("Camera", tag, "loaned out.")
                        found = True

                if not found:
                    print("Camera not found or already loaned out.")

            elif t == "2":
                for i in l:
                    if i[2] == "Yes":
                        print(i[0], i[1])

                tag = input("Enter asset tag > ")
                d = input("Enter due date > ")

                found = False
                for i in l:
                    if i[0] == tag and i[2] == "Yes":
                        i[2] = "No"
                        i[3] = d
                        print("Laptop", tag, "loaned out.")
                        found = True

                if not found:
                    print("Laptop not found or already loaned out.")

            else:
                print("Invalid item type.")

        elif x == 4:
            print("\n==============================================")
            print("Return an item")
            print("==============================================")
            print("1. Digital Camera")
            print("2. Laptop")

            t = input("Enter option to select item type > ")

            if t == "1":
                tag = input("Enter asset tag > ")

                found = False
                for i in c:
                    if i[0] == tag and i[2] == "No":
                        i[2] = "Yes"
                        i[3] = ""
                        print("Camera", tag, "returned.")
                        found = True

                if not found:
                    print("Camera not found or is not on loan.")

            elif t == "2":
                tag = input("Enter asset tag > ")

                found = False
                for i in l:
                    if i[0] == tag and i[2] == "No":
                        i[2] = "Yes"
                        i[3] = ""
                        print("Laptop", tag, "returned.")
                        found = True

                if not found:
                    print("Laptop not found or is not on loan.")

            else:
                print("Invalid item type.")

        elif x == 5:
            print("\n==============================================")
            print("Available Items Count")
            print("==============================================")

            print("Cameras available:", count_available(c))
            print("Laptops available:", count_available(l))
            print("Total available:", count_available(c) + count_available(l))

            input("\nPress Enter to return to the main menu...")


# ============================================================
# Start the program
# ============================================================

go()
