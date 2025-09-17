import re
from User import User
from Screen import Screen
from InputValidator import InputValidator

class ManageUsersScreens(Screen):
    @staticmethod
    def _print_user_card(user):
           print("================================================")
           print(f"Username: {user.username}")
           print(f"Name: {user.first_name} {user.last_name}")
           print(f"Email: {user.email}")
           print(f"Phone: {user.phone}")
           print(f"Permissions: {user.permissions}")
           print("================================================")
    @staticmethod
    def _read_string_with_empty(prompt, allow_empty=True):
       """دالة للقراءة مع السماح بالإدخال الفارغ"""
       while True:
           try:
               value = input(prompt).strip()
               if allow_empty or value:  # السماح بالفارغ أو إذا كان هناك قيمة
                   return value
               print("❌ This field cannot be empty. Please enter a value or press Enter to keep current.")
           except KeyboardInterrupt:
               print("\nOperation cancelled.")
               return ""
           except Exception as e:
               print(f"❌ Error reading input: {e}")
    @staticmethod
    def add_new_user():
      Screen.draw_header("Add New User Screen")
      
      # الحصول على أسماء المستخدمين الحاليين للتحقق
      existing_usernames = [u.username for u in User.get_all_users()]
      
      while True:
          username = InputValidator.read_string("Please Enter UserName: ")
          
          # التحقق من أن اسم المستخدم يحتوي على أحرف فقط
          if not username.isalpha():
              print("❌ Username must contain only letters (a-z, A-Z). No numbers or symbols allowed.")
              continue
              
          if username in existing_usernames:
              print("❌ Username already exists. Please choose another one.")
          else:
              break
      
      first = InputValidator.read_string("Enter FirstName: ")
      last = InputValidator.read_string("Enter LastName: ")
      
      # Email
      while True:
          email = InputValidator.read_string("Enter Email: ")
          if re.match(r"^[^@\s]+@[^@\s]+\.[A-Za-z0-9]+$", email):
              break
          print("❌ Invalid email format.")
      
      # Phone
      while True:
          phone = InputValidator.read_string("Enter Phone: ")
          if re.match(r"^(71|73|77|78)\d{7}$", phone):
              break
          print("❌ Phone must be 9 digits and start with 71,73,77 or 78.")
      
      # Password
      while True:
          password = InputValidator.read_string("Enter Password: ")
          if (len(password) >= 8 and re.search(r"[A-Za-z]", password) and 
              re.search(r"\d", password) and re.search(r"[^A-Za-z0-9]", password)):
              break
          print("❌ Password must be >=8 chars with letters, numbers, symbols.")
      
      # الصلاحيات
      full_access = InputValidator.read_string("Do you want to give full access? y/n? ")
      
      if full_access.lower() == "y":
          permissions = -1
      else:
          permissions = 0
          print("Do you want to give access to :")
          
          if InputValidator.read_string("Show Client List? y/n? ") == "y":
              permissions |= User.PERM_LIST_CLIENTS
          
          if InputValidator.read_string("Add New Client? y/n? ") == "y":
              permissions |= User.PERM_ADD_CLIENT
          
          if InputValidator.read_string("Delete Client? y/n? ") == "y":
              permissions |= User.PERM_DELETE_CLIENT
          
          if InputValidator.read_string("Update Client? y/n? ") == "y":
              permissions |= User.PERM_UPDATE_CLIENT
          
          if InputValidator.read_string("Find Client? y/n? ") == "y":
              permissions |= User.PERM_FIND_CLIENT
          
          if InputValidator.read_string("Transactions? y/n? ") == "y":
              permissions |= User.PERM_TRANSACTIONS
          
          if InputValidator.read_string("Manage Users? y/n? ") == "y":
              permissions |= User.PERM_MANAGE_USERS
          
          if InputValidator.read_string("Login register? y/n? ") == "y":
              permissions |= User.PERM_LOGIN_REGISTER
          
          if permissions == 255:
              permissions = -1
      
      new_user = User.get_add_new_user(username, password, permissions)
      new_user.first_name = first
      new_user.last_name = last
      new_user.email = email
      new_user.phone = phone
      
      res, error_msg = new_user.save()
      
      if res == User.SAVE_SUCCEEDED:
          print("\n✅ User Added Successfully :-)\n")
          ManageUsersScreens._print_user_card(new_user)
      else:
          print(f"❌ Failed to add user. Reason: {error_msg}")

    @staticmethod
    def update_user():
       Screen.draw_header("Update User Screen")
       
       # الحصول على أسماء المستخدمين الحاليين للتحقق (للتأكد من عدم التكرار)
       existing_usernames = [u.username for u in User.get_all_users()]
       
       while True:
           username = InputValidator.read_string("Please Enter User UserName: ")
           
           # التحقق من أن اسم المستخدم يحتوي على أحرف فقط
           if not username.isalpha():
               print("❌ Username must contain only letters (a-z, A-Z). No numbers or symbols allowed.")
               continue
               
           user = User.find(username)
           
           if user.is_empty():
               print("❌ User not found.")
               # إعطاء خيار المحاولة مرة أخرى أو الخروج
               retry = InputValidator.read_string("Do you want to try again? (y/n): ")
               if retry.lower() != 'y':
                   return
           else:
               break
       
       ManageUsersScreens._print_user_card(user)
       confirm = InputValidator.read_string("Are you sure you want to update this User y/n? ")
       if confirm.lower() != "y":
           print("❌ Update cancelled.")
           return
       
       # -------- تحديث اسم المستخدم مع التحقق --------
       while True:
           new_username = ManageUsersScreens._read_string_with_empty(f"Enter Username [{user.username}]: ", allow_empty=True)
           if not new_username:  # إذا ضغط Enter فقط، احتفظ بالقيمة القديمة
               break
               
           # التحقق من أن اسم المستخدم يحتوي على أحرف فقط
           if not new_username.isalpha():
               print("❌ Username must contain only letters (a-z, A-Z). No numbers or symbols allowed.")
               continue
               
           # التحقق من عدم تكرار اسم المستخدم (إذا كان مختلفاً عن الاسم الحالي)
           if new_username != user.username and new_username in existing_usernames:
               print("❌ Username already exists. Please choose another one.")
               continue
               
           user.username = new_username
           break
       
       # -------- تحديث الاسم الأول مع التحقق --------
       while True:
           new_first = ManageUsersScreens._read_string_with_empty(f"Enter FirstName [{user.first_name}]: ", allow_empty=True)
           if not new_first:  # إذا ضغط Enter فقط، احتفظ بالقيمة القديمة
               break
           if len(new_first) >= 2:  # تحقق بسيط أن الاسم ليس قصيراً جداً
               user.first_name = new_first
               break
           print("❌ First name must be at least 2 characters.")
       
       # -------- تحديث الاسم الأخير مع التحقق --------
       while True:
           new_last = ManageUsersScreens._read_string_with_empty(f"Enter LastName [{user.last_name}]: ", allow_empty=True)
           if not new_last:
               break
           if len(new_last) >= 2:
               user.last_name = new_last
               break
           print("❌ Last name must be at least 2 characters.")
       
       # -------- تحديث البريد الإلكتروني مع التحقق --------
       while True:
           new_email = ManageUsersScreens._read_string_with_empty(f"Enter Email [{user.email}]: ", allow_empty=True)
           if not new_email:
               break
           if re.match(r"^[^@\s]+@[^@\s]+\.[A-Za-z0-9]+$", new_email):
               user.email = new_email
               break
           print("❌ Invalid email format. Please try again.")
       
       # -------- تحديث رقم الهاتف مع التحقق --------
       while True:
           new_phone = ManageUsersScreens._read_string_with_empty(f"Enter Phone [{user.phone}]: ", allow_empty=True)
           if not new_phone:
               break
           if re.match(r"^(71|73|77|78)\d{7}$", new_phone):
               user.phone = new_phone
               break
           print("❌ Phone must be 9 digits and start with 71,73,77 or 78.")
       
       # -------- تحديث كلمة المرور مع التحقق --------
       while True:
           new_password = ManageUsersScreens._read_string_with_empty("Enter New Password (leave blank to keep current): ", allow_empty=True)
           if not new_password:
               break
           if (len(new_password) >= 8
               and re.search(r"[A-Za-z]", new_password)
               and re.search(r"\d", new_password)
               and re.search(r"[^A-Za-z0-9]", new_password)):
               user.password = new_password
               break
           print("❌ Password must be >=8 chars with letters, numbers, symbols.")
       
       # -------- تحديث الصلاحيات مع التحقق --------
       while True:
           full_access = ManageUsersScreens._read_string_with_empty("Do you want to give full access? y/n? (press Enter to keep current): ", allow_empty=True)
           if not full_access:  # إذا ضغط Enter فقط، احتفظ بالصلاحيات الحالية
               break
           
           if full_access.lower() == "y":
               user.permissions = -1
               break
           elif full_access.lower() == "n":
               permissions = user.permissions  # البدء بالصلاحيات الحالية
               
               print("Do you want to give access to: (press Enter to keep current setting)")
               
               # دالة مساعدة للتحقق من كل صلاحية
               def ask_permission(question, permission_value, current_has_permission):
                   while True:
                       answer = ManageUsersScreens._read_string_with_empty(f"{question} [{'y' if current_has_permission else 'n'}]? ", allow_empty=True)
                       if not answer:  # إذا ضغط Enter، احتفظ بالإعداد الحالي
                           return permission_value if current_has_permission else 0
                       if answer.lower() == "y":
                           return permission_value
                       elif answer.lower() == "n":
                           return 0
                       print("❌ Please enter 'y' or 'n' or press Enter to keep current")
               
               # التحقق من كل صلاحية مع الاحتفاظ بالقيم الحالية
               current_perms = user.permissions
               permissions = 0
               
               permissions |= ask_permission("Show Client List", 1, current_perms & 1)
               permissions |= ask_permission("Add New Client", 2, current_perms & 2)
               permissions |= ask_permission("Delete Client", 4, current_perms & 4)
               permissions |= ask_permission("Update Client", 8, current_perms & 8)
               permissions |= ask_permission("Find Client", 16, current_perms & 16)
               permissions |= ask_permission("Transactions", 32, current_perms & 32)
               permissions |= ask_permission("Manage Users", 64, current_perms & 64)
               permissions |= ask_permission("Login register", 128, current_perms & 128)
               
               # التحويل التلقائي إلى -1 إذا كانت جميع الصلاحيات مفعلة
               if permissions == 255:
                   user.permissions = -1
               else:
                   user.permissions = permissions
               break
           else:
               print("❌ Please enter 'y' or 'n' or press Enter to keep current")
       
       user.mode = User.UPDATE_MODE
       
       # -------- حفظ --------
       res, error_msg = user.save()
       if res == User.SAVE_SUCCEEDED:
           print("\n✅ User Updated Successfully :-)\n")
           ManageUsersScreens._print_user_card(user)
       else:
           print(f"❌ Failed to update user. Reason: {error_msg}")
       # ✅ البحث عن مستخدم
    @staticmethod
    def find_user():
        Screen.draw_header("Find User")
        username = InputValidator.read_string("Enter Username to search: ")
        user = User.find(username)
        if user.is_empty():
            print("❌ User not found.")
        else:
            ManageUsersScreens._print_user_card(user)
       
       # ✅ طباعة كرت مستخدم
      
    @staticmethod
    def list_users():
        Screen.draw_header("List Users")
        users = User.get_all_users()
        
        # طباعة بشكل منظم
        print("=" * 80)
        print(f"{'Username':<15} | {'Full Name':<20} | {'Permissions':<12}")
        print("=" * 80)
        
        for user in users:
            full_name = f"{user.first_name} {user.last_name}"
            print(f"{user.username:<15} | {full_name:<20} | {user.permissions:<12}")
        
        print("=" * 80)
        print(f"Total Users: {len(users)}")
        

    @staticmethod
    def delete_user():
       Screen.draw_header("Delete User")
       username = InputValidator.read_string("Enter Username to delete: ")
       
       # التحقق أولاً إذا كان المستخدم موجود
       user = User.find(username)
       if user.is_empty():
           print("❌ User not found.")
           return
       
       # عرض معلومات المستخدم للمستخدم للتأكد
       ManageUsersScreens._print_user_card(user)
       
       # طلب التأكيد
       confirm = InputValidator.read_string("Are you sure you want to delete this user? (y/n): ")
       if confirm.lower() != 'y':
           print("❌ Deletion cancelled.")
           return
       
       # الحذف
       if User.delete_by_username(username):
           print("✅ User deleted successfully.")
       else:
           print("❌ Failed to delete user.")