# TransactionScreens.py
from Screen import Screen
from TransactionService import TransactionService
from InputValidator import InputValidator
from User import User
from Client import Client  # ✅ للتحقق من الحسابات


class TransactionScreens(Screen):
    @staticmethod
    def show(current_user):
        # ✅ تحقق من الصلاحية قبل الدخول
        if not current_user.check_access_permission(User.PERMISSIONS["TRANSACTIONS"]):
            print("❌ You don’t have permission to access transactions.")
            return

        while True:
            Screen.draw_header("Transactions")
            print("[1] Deposit")
            print("[2] Withdraw")
            print("[3] Transfer")
            print("[4] Transfer Log")
            print("[0] Back")

            choice = input("Choose [0-4]: ").strip()

            if choice == "1":
                TransactionScreens.deposit(current_user)
            elif choice == "2":
                TransactionScreens.withdraw(current_user)
            elif choice == "3":
                TransactionScreens.transfer(current_user)
            elif choice == "4":
                TransactionScreens.transfer_log(current_user)
            elif choice == "0":
                break
            else:
                print("❌ Invalid choice, try again.")

            input("Press Enter to continue...")

    # ---------------- Deposit ----------------
    @staticmethod
    def deposit(current_user):
        while True:
            acc = InputValidator.read_string("Account Number: ")
            if not Client.is_client_exist(acc):
                print("❌ Invalid account number. Please try again.")
                continue
            break

        amount = InputValidator.read_float("Amount: ")
        if TransactionService.deposit(acc, amount):
            print(f"✅ Deposit successful by {current_user.username}.")
        else:
            print("❌ Failed to deposit.")

    # ---------------- Withdraw ----------------
    @staticmethod
    def withdraw(current_user):
        while True:
            acc = InputValidator.read_string("Account Number: ")
            if not Client.is_client_exist(acc):
                print("❌ Invalid account number. Please try again.")
                continue
            break

        amount = InputValidator.read_float("Amount: ")
        if TransactionService.withdraw(acc, amount):
            print(f"✅ Withdraw successful by {current_user.username}.")
        else:
            print("❌ Failed to withdraw (maybe insufficient balance).")

    # ---------------- Transfer ----------------
    @staticmethod
    def transfer(current_user):
        while True:
            src = InputValidator.read_string("From Account: ")
            if not Client.is_client_exist(src):
                print("❌ Invalid source account. Please try again.")
                continue
            break

        while True:
            dst = InputValidator.read_string("To Account: ")
            if not Client.is_client_exist(dst):
                print("❌ Invalid destination account. Please try again.")
                continue
            if dst == src:
                print("❌ Source and destination accounts must be different.")
                continue
            break

        amount = InputValidator.read_float("Amount: ")
        if TransactionService.transfer(src, dst, amount):
            print(f"✅ Transfer successful by {current_user.username}.")
        else:
            print("❌ Transfer failed (maybe insufficient balance).")

    # ---------------- Transfer Log ----------------
    @staticmethod
    def transfer_log(current_user):
        logs = TransactionService.transfer_log()
        if not logs:
            print("No transfer logs found.")
        else:
            print("==== Transfer Logs ====")
            for log in logs:
                print(log)

