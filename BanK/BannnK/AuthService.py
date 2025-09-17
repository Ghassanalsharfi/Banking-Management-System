# AuthService.py
import datetime
from User import User

SEP = "#//#"
LOGIN_LOG_FILE = "LoginRegister.txt"

class AuthService:
    current_user: User = None
    permissions=0
    @staticmethod
    def login(username: str, password: str) -> bool:
        user = User.find(username, password)
        if user.is_empty():
            return False
        AuthService.current_user = user
        AuthService._register_login(user, password)
        return True

    @staticmethod
    def logout() -> None:
        AuthService.current_user = None

    @staticmethod
    def is_authenticated() -> bool:
        return AuthService.current_user is not None

    @staticmethod
    def _register_login(user: User, password: str) -> None:
        dt = datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        line = SEP.join([
            dt,
            user.username,
            password,
            str(user.permissions)
        ])
        with open(LOGIN_LOG_FILE, "a", encoding="utf-8") as f:
            f.write(line + "\n")

    @staticmethod
    def get_login_register_list() -> list:
        try:
            with open(LOGIN_LOG_FILE, "r", encoding="utf-8") as f:
                lines = [ln.strip() for ln in f if ln.strip()]
        except FileNotFoundError:
            return []
        records = []
        for ln in lines:
            parts = ln.split(SEP)
            if len(parts) >= 4:
                try:
                    perm = int(parts[3])
                except:
                    perm = 0
                records.append({
                    "DateTime": parts[0],
                    "UserName": parts[1],
                    "Password": parts[2],
                    "Permissions": perm
                })
        return records
