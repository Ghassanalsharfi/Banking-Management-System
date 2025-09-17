from Screen import Screen
from AuthService import AuthService
from MainScreen import MainScreen


class LoginScreen(Screen):
    @staticmethod
    def show():
        Screen.draw_header("Login")

        username = input("Username: ")
        password = input("Password: ")
        from AuthService import AuthService
        
        current_user = AuthService.current_user
       
            
        # التحقق إذا كان المستخدم لديه صلاحيات 0
        if AuthService.login(username, password):
            current_user = AuthService.current_user
            
            # التحقق إذا كان المستخدم لديه صلاحيات 0
            if current_user.permissions == 0:
                print("❌ Your account has no permissions. Please contact administrator.")
                AuthService.logout()  # تسجيل الخروج فورًا
                input("Press Enter to continue...")
                return  # العودة دون الدخول إلى MainScreen
        if AuthService.login(username, password):
            print(f"✅ Welcome {username}!")
            MainScreen.show()   
        else:
            print("❌ Invalid username or password.")