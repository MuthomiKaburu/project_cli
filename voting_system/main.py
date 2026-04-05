from operations import *
from file_handler import save_data, load_data


def menu():
    while True:
        print("\n--- Voting System ---")
        print("1. Register Voter")
        print("2. Add Candidate")
        print("3. Vote")
        print("4. View Results")
        print("5. View Voters")
        print("6. View Candidates")
        print("7. Update Voter")
        print("8. Update Candidate")
        print("9. Delete Voter")
        print("10. Delete Candidate")
        print("11. Exit")

        choice = input("Enter choice: ")

        if choice == "1":
            register_voter()
        elif choice == "2":
            add_candidate()
        elif choice == "3":
            cast_vote()
        elif choice == "4":
            view_results()
        elif choice == "5":
            view_voters()
        elif choice == "6":
            view_candidates()
        elif choice == "7":
            update_voter()
        elif choice == "8":
            update_candidate()
        elif choice == "9":
            delete_voter()
        elif choice == "10":
            delete_candidate()
        elif choice == "11":
            save_data()
            print("Exiting...")
            break
        else:
            print("Invalid choice.")


if __name__ == "__main__":
    load_data()
    menu()