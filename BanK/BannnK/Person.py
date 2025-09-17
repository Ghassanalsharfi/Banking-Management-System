class Person:
    _first_name=None
    _last_name=None
    _email=None
    _phone=None



    def __init__(self, first_name, last_name, email, phone):
        self._first_name = first_name
        self._last_name = last_name
        self._email = email
        self._phone = phone

    def get_first_name(self):
        return self._first_name

    def set_first_name(self, first_name):
        self._first_name = first_name

    def get_last_name(self):
        return self._last_name

    def set_last_name(self, last_name):
        self._last_name = last_name

    def get_email(self):
        return self._email

    def set_email(self, email):
        self._email = email

    def get_phone(self):
        return self._phone

    def set_phone(self, phone):
        self._phone = phone

    def Getfull_name(self):
        return f"{self._first_name} {self._last_name}"
    
    def PrintFullName(self):
        print(self.Getfull_name(self))

    