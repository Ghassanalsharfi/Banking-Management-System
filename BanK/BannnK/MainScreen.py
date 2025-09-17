# MainScreen.py
from Screen import Screen
from ClientScreens import ClientsScreens
from TransactionScreens import TransactionScreens
from UserScreens import UserScreens
from LoginRegisterScreen import LoginRegisterScreen
from CurrencyScreens import CurrencyScreens
from AuthService import AuthService
from ManageUsersScreens import ManageUsersScreens
from User import  User
    

class MainScreen(Screen):
    @staticmethod
    def show():
        while True:
            Screen.draw_header("Main Screen", "Main Menu")
            current_user = AuthService.current_user

            # لو مافي مستخدم مسجل دخول
            if current_user is None:
                print("[1] Login")
                print("[2] Exit")
                choice = input("Choose [1-2]: ")
                if choice == "1":
                    from LoginScreen import LoginScreen
                    LoginScreen.show()
                elif choice == "2":
                    break
                else:
                    print("❌ Invalid choice. Try again.")
                continue

            # قائمة ديناميكية حسب الصلاحيات
            options = {}
            idx = 1

            # Clients
            if current_user.permissions == -1 or (current_user.permissions & User.PERM_LIST_CLIENTS):
                print(f"[{idx}] Clients")
                options[str(idx)] = lambda: ClientsScreens.show(current_user)
                idx += 1

            # Transactions
            if current_user.permissions == -1 or (current_user.permissions & User.PERM_TRANSACTIONS):
                print(f"[{idx}] Transactions")
                options[str(idx)] = lambda: TransactionScreens.show(current_user)
                idx += 1

            # Currency Exchange (دائمًا متاح)
            print(f"[{idx}] Currency Exchange")
            options[str(idx)] = lambda: CurrencyScreens.show()
            idx += 1

            # Manage Users
            if current_user.permissions == -1 or (current_user.permissions & User.PERM_MANAGE_USERS):
                print(f"[{idx}] Manage Users")
                options[str(idx)] = lambda: UserScreens.show()
                idx += 1

            # Login Register
            if current_user.permissions == -1 or (current_user.permissions & User.PERM_LOGIN_REGISTER):
                print(f"[{idx}] Login Register")
                options[str(idx)] = lambda: LoginRegisterScreen.show()
                idx += 1

            # Logout (دائمًا متاح)
            print(f"[{idx}] Logout")
            options[str(idx)] = lambda: AuthService.logout()
            idx += 1

            choice = input(f"Choose [1-{idx-1}]: ")
            action = options.get(choice)
            if action:
                action()
            else:
                print("❌ Invalid choice. Try again.")
