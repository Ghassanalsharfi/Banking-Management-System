
# LoginRegisterScreen.py
from Screen import Screen
from AuthService import AuthService

class LoginRegisterScreen(Screen):
    @staticmethod
    def show():
        Screen.draw_header("Login Register")
        logs = AuthService.get_login_register_list()
        if not logs:
            print("No login records found.")
        else:
            for log in logs:
                print(log)               