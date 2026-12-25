
# ==========================================
# SMART ATTENDANCE MANAGEMENT SYSTEM
# Developed using Python
# ==========================================

def main_menu():

    while True:

        print("\n======================================")
        print("   SMART ATTENDANCE MANAGEMENT SYSTEM")
        print("======================================")

        print("1. Admin Login")
        print("2. Add Student")
        print("3. View Students")
        print("4. Mark Attendance")
        print("5. View Attendance")
        print("6. Attendance Report")
        print("7. Exit")

        choice = input("\nEnter your choice (1-7): ")

        if choice == "1":
            print("\nAdmin Login Selected")

        elif choice == "2":
            print("\nAdd Student Selected")

        elif choice == "3":
            print("\nView Students Selected")

        elif choice == "4":
            print("\nMark Attendance Selected")

        elif choice == "5":
            print("\nView Attendance Selected")

        elif choice == "6":
            print("\nAttendance Report Selected")

        elif choice == "7":
            print("\nThank you for using Smart Attendance System!")
            break

        else:
            print("\nInvalid Choice! Please enter 1 to 7.")


# Start Application
if __name__ == "__main__":
    main_menu()
