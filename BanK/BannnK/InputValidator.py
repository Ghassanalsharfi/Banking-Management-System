import re


class InputValidator:
    @staticmethod
    def read_string(prompt):
        value = input(prompt).strip()
        if not value:
            raise ValueError("❌ Input cannot be empty.")
        return value

    @staticmethod
    def read_float(prompt):
        value = input(prompt).strip()
        try:
            return float(value)
        except ValueError:
            raise ValueError("❌ Invalid number format.")
    @staticmethod
    def read_int(prompt: str) -> int:
        while True:
            try:
                return int(input(prompt).strip())
            except ValueError:
                print("❌ Invalid number, please enter a valid integer.")
    # ✅ تحقق من رقم الهاتف
    @staticmethod
    def is_valid_phone(phone: str) -> bool:
        return (
            phone.isdigit()
            and len(phone) == 9
            and phone.startswith(("73", "77", "78", "71"))
        )

    # ✅ تحقق من البريد
    @staticmethod
    def is_valid_email(email: str) -> bool:
        return re.match(r"^[\w\.-]+@[\w\.-]+\.\w+$", email) is not None

    # ✅ تحقق من كلمة المرور
    @staticmethod
    def is_valid_password(password: str) -> bool:
        if len(password) < 8:
            return False
        has_letter = re.search(r"[A-Za-z]", password)
        has_number = re.search(r"[0-9]", password)
        has_symbol = re.search(r"[^A-Za-z0-9]", password)
        return all([has_letter, has_number, has_symbol])

    # ✅ تحقق من اسم المستخدم
    @staticmethod
    def is_valid_username(username: str, existing_usernames: list) -> None:
        if not username.isalpha():  # لازم يكون فقط أحرف
            raise ValueError("❌ Username must contain only letters.")
        if username in existing_usernames:
            raise ValueError("❌ Username already exists.")

    # ✅ تحقق من الرصيد/السعر
    @staticmethod
    def is_valid_amount(amount: str) -> float:
        try:
            return float(amount)
        except ValueError:
            raise ValueError("❌ Invalid amount. Must be a number.")
    @staticmethod
    def is_valid_username_format(username: str) -> bool:
        """
        التحقق من أن اسم المستخدم يحتوي على أحرف فقط
        """
        return username.isalpha()
    
    @staticmethod
    def read_username(prompt: str, existing_usernames: list = None) -> str:
        """
        قراءة اسم مستخدم مع التحقق من التنسيق والتكرار
        """
        while True:
            username = InputValidator.read_string(prompt)
            
            if not InputValidator.is_valid_username_format(username):
                print("❌ Username must contain only letters (a-z, A-Z). No numbers or symbols allowed.")
                continue
                
            if existing_usernames and username in existing_usernames:
                print("❌ Username already exists. Please choose another one.")
                continue
                
            return username