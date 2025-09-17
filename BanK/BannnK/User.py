import os
from datetime import datetime
from Person import Person

USERS_FILE = "Users.txt"
SEP = "#//#"


class User(Person):
    EMPTY_MODE = 0
    UPDATE_MODE = 1
    ADDNEW_MODE = 2

    SAVE_FAILED_EMPTY = 0
    SAVE_SUCCEEDED = 1
    SAVE_FAILED_EXISTS = 2

    PERMISSIONS = {
        "ALL": -1,
        "LIST_CLIENTS": 1,
        "ADD_CLIENT": 2,
        "DELETE_CLIENT": 4,
        "UPDATE_CLIENT": 8,
        "FIND_CLIENT": 16,
        "TRANSACTIONS": 32,
        "MANAGE_USERS": 64,
        "SHOW_LOGIN": 128
    }

   # صلاحيات على شكل ثوابت
    PERM_ALL = -1
    PERM_LIST_CLIENTS = 1
    PERM_ADD_CLIENT = 2
    PERM_DELETE_CLIENT = 4
    PERM_UPDATE_CLIENT = 8
    PERM_FIND_CLIENT = 16
    PERM_TRANSACTIONS = 32
    PERM_MANAGE_USERS = 64
    PERM_LOGIN_REGISTER = 128
     
     
    def __init__(self, first_name="", last_name="", email="", phone="",
                 mode=UPDATE_MODE, username="", password="", permissions=0):
        try:
            super().__init__(first_name, last_name, email, phone)
        except Exception:
            pass

        self.first_name = first_name
        self.last_name = last_name
        self.email = email
        self.phone = phone

        try:
            self.mode = int(mode)
        except Exception:
            self.mode = User.UPDATE_MODE
        self.username = username
        self.password = password
        try:
            self.permissions = int(permissions)
        except Exception:
            self.permissions = 0

        self.marked_for_delete = False

    # ------------ parsing lines ------------
    @staticmethod
    def _line_to_user(line: str):
        parts = [p.strip() for p in line.rstrip("\n\r").split(SEP)]
        if not parts or all(p == "" for p in parts):
            raise ValueError("Empty/invalid line")

        if len(parts) == 8:
            first, last, email, phone, mode_str, username, password, perm_str = parts
            try:
                mode = int(mode_str)
            except Exception:
                mode = User.UPDATE_MODE
            try:
                perms = int(perm_str)
            except Exception:
                perms = 0
            return User(first, last, email, phone, mode, username, password, perms)

        elif len(parts) == 7:
            first, last, email, phone, username, password, perm_str = parts
            try:
                perms = int(perm_str)
            except Exception:
                perms = 0
            return User(first, last, email, phone, User.UPDATE_MODE, username, password, perms)
        else:
            if len(parts) >= 3:
                perm_token = parts[-1]
                pwd = parts[-2]
                uname = parts[-3]
                rest = parts[:-3]
                first = rest[0] if len(rest) > 0 else ""
                last = rest[1] if len(rest) > 1 else ""
                email = rest[2] if len(rest) > 2 else ""
                phone = rest[3] if len(rest) > 3 else ""
                try:
                    perms = int(perm_token)
                except Exception:
                    perms = 0
                return User(first, last, email, phone, User.UPDATE_MODE, uname, pwd, perms)
            raise ValueError(f"Invalid Users.txt line: {line}")

    @staticmethod
    def _user_to_line(user, sep=SEP):
        first = getattr(user, "first_name", "") or ""
        last = getattr(user, "last_name", "") or ""
        email = getattr(user, "email", "") or ""
        phone = getattr(user, "phone", "") or ""
        return sep.join([
            first,
            last,
            email,
            phone,
            str(getattr(user, "mode", User.UPDATE_MODE)),
            getattr(user, "username", ""),
            getattr(user, "password", ""),
            str(getattr(user, "permissions", 0))
        ])

    # ------------ file IO ------------
    @staticmethod
    def _load_users_from_file(filename=USERS_FILE):
        users = []
        if not os.path.exists(filename):
            return users
        with open(filename, "r", encoding="utf-8") as f:
            for line in f:
                if not line.strip():
                    continue
                try:
                    u = User._line_to_user(line)
                    users.append(u)
                except Exception:
                    continue
        return users

    @staticmethod
    def _save_users(users, filename=USERS_FILE):
        with open(filename, "w", encoding="utf-8") as f:
            for u in users:
                if not getattr(u, "marked_for_delete", False):
                    f.write(User._user_to_line(u) + "\n")

    @staticmethod
    def _add_line_to_file(line, filename=USERS_FILE):
        with open(filename, "a", encoding="utf-8") as f:
            f.write(line + "\n")

    # ------------ helpers ------------
    @staticmethod
    def _get_empty_user():
        return User("", "", "", "", User.EMPTY_MODE, "", "", 0)

    def save(self):
      if self.mode == User.EMPTY_MODE:
          return User.SAVE_FAILED_EMPTY, "Cannot save an empty user object"
      
      users = User._load_users_from_file()
      
      if self.mode == User.UPDATE_MODE:
          replaced = False
          for i, u in enumerate(users):
              if u.username == self.username:
                  users[i] = self
                  replaced = True
                  break
          
          if not replaced:
              # عند التحديث إذا لم يوجد المستخدم، نضيفه كجديد
              if User.is_user_exist(self.username):
                  return User.SAVE_FAILED_EXISTS, "Username already exists"
              users.append(self)
          
          User._save_users(users)
          return User.SAVE_SUCCEEDED, "User updated successfully"
      
      elif self.mode == User.ADDNEW_MODE:
          # التحقق من وجود الاسم فقط في حالة الإضافة الجديدة
          if User.is_user_exist(self.username):
              return User.SAVE_FAILED_EXISTS, "Username already exists"
          
          users.append(self)
          User._save_users(users)
          self.mode = User.UPDATE_MODE
          return User.SAVE_SUCCEEDED, "User added successfully"
      
      return User.SAVE_FAILED_EMPTY, "Unknown error occurred"

    def delete(self):
        users = User._load_users_from_file()
        new_users = []
        deleted = False
        for u in users:
            if u.username == self.username:
                deleted = True
                continue
            new_users.append(u)
        if deleted:
            User._save_users(new_users)
            self.__dict__ = User._get_empty_user().__dict__
            return True
        return False

    @staticmethod
    def delete_by_username(username):
        users = User._load_users_from_file()
        new_users = []
        deleted = False
        for u in users:
            if u.username == username:
                deleted = True
                continue
            new_users.append(u)
        if deleted:
            User._save_users(new_users)
            return True
        return False

    @staticmethod
    def is_user_exist(username):
        u = User.find(username)
        return not u.is_empty()

    @staticmethod
    def find(username, password=None):
        users = User._load_users_from_file()
        for u in users:
            if u.username == username:
                if password is None or u.password == password:
                    return u
        return User._get_empty_user()

    @staticmethod
    def Find(username, password=None):
        return User.find(username, password)

    @staticmethod
    def get_all_users():
        return User._load_users_from_file()

    # ------------ login register helpers ------------
    def _prepare_login_record(self, sep=SEP):
        return sep.join([
            datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
            self.username,
            self.password,
            str(self.permissions)
        ])

    def register_login(self, filename="LoginRegister.txt"):
        line = self._prepare_login_record()
        with open(filename, "a", encoding="utf-8") as f:
            f.write(line + "\n")

    @staticmethod
    def _convert_login_line(line, sep=SEP):
        parts = [p.strip() for p in line.strip().split(sep)]
        return {
            "datetime": parts[0] if len(parts) > 0 else "",
            "username": parts[1] if len(parts) > 1 else "",
            "password": parts[2] if len(parts) > 2 else "",
            "permissions": int(parts[3]) if len(parts) > 3 and parts[3].lstrip("-").isdigit() else 0
        }

    @staticmethod
    def get_login_records(filename="LoginRegister.txt"):
        records = []
        if os.path.exists(filename):
            with open(filename, "r", encoding="utf-8") as f:
                for line in f:
                    if not line.strip():
                        continue
                    records.append(User._convert_login_line(line))
        return records

    # ------------ misc ------------
    def check_access_permission(self, permission):
        if self.permissions == User.PERMISSIONS["ALL"]:
            return True
        return (self.permissions & permission) == permission

    def is_empty(self):
        return self.mode == User.EMPTY_MODE

    @staticmethod
    def get_add_new_user(username, password="", permissions=0):
        return User("", "", "", "", User.ADDNEW_MODE, username, password, permissions)

    def get_username(self): return self.username
    def set_username(self, v): self.username = v
    def get_password(self): return self.password
    def set_password(self, v): self.password = v
    def get_permissions(self): return self.permissions
    def set_permissions(self, v): self.permissions = int(v)