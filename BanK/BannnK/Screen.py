# Screen.py
import datetime
from AuthService import AuthService

class Screen:
    @staticmethod
    def draw_header(title, subtitle=""):
        print("\n" + "_"*60)
        print(f"{title.center(60)}")
        if subtitle:
            print(f"{subtitle.center(60)}")
        print("_"*60 + "\n")
        user = getattr(AuthService, "current_user", None)
        uname = "Guest"
        if user and getattr(user, "username", None):
            uname = user.username
        print(f"User: {uname}")
        print(f"Date: {datetime.datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
        print("="*60)
