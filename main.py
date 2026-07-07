from logger import tracker
import database_connection as dc

# region Temporary Menu
def Menu():
    print("========================================\n"
        "Hospital Intelligence Platform\n"
        "========================================\n\n"

        "1. Import Dataset\n"
        "2. Database Statistics\n"
        "3. Analytics Dashboard\n"
        "4. Predict Patient Risk\n"
        "5. Generate Report\n"
        "6. Export Results\n"
        "7. Settings\n"
        "8. Exit\n")
    
    
# endregion


def main():
    session = True
    tracker.StartSession() 
    
    # Connect to database
    try:
        conn = dc.ConnectDb()
    except Exception as e:
        tracker.UpdateSession("ERROR", f"Could not connect to Database - {e}")
        tracker.EndSession()
        session = False
        return session
    
    while session:
        menu_choice = 8

        if not isinstance(menu_choice, int) and menu_choice > 8:
            print("Please enter a number between 1 to 8")
            continue
        
        if menu_choice == 1:
            print("Option 1")

        if menu_choice == 2:
            print("Option 2")

        if menu_choice == 3:
            print("Option 3")

        if menu_choice == 4:
            print("Option 4")

        if menu_choice == 5:
            print("Option 5")

        if menu_choice == 6:
            print("Option 6")

        if menu_choice == 7:
            print("Option 7")

        if menu_choice == 8:
            print("Exiting Program...")
            conn.close()
            print("Goodbye")
            tracker.EndSession()
            session = False
            break
        

    return session





if __name__ == "__main__":
   session = main()

   if session is False:
       raise SystemExit("Stopping Program.")
