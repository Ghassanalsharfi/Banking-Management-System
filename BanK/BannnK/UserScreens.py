from Screen import Screen
from ManageUsersScreens import ManageUsersScreens

class UserScreens(Screen):
    @staticmethod
    def show():
       while True:
        Screen.draw_header("Manage Users")
        print("[1] List Users")
        print("[2] Add User")
        print("[3] Delete User")
        print("[4] Update User")
        print("[5] Find User")
        print("[6] Back")
        choice = input("Choose [1-6]: ")

        if choice == "1": ManageUsersScreens.list_users()
        elif choice == "2": ManageUsersScreens.add_new_user()
        elif choice == "3": ManageUsersScreens.delete_user()
        elif choice == "4": ManageUsersScreens.update_user()
        elif choice == "5": ManageUsersScreens.find_user()
        elif choice=="6":
           break