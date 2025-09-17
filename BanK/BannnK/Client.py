from datetime import datetime
from typing import List, Optional
from Person import Person
from DataStore import DataStore
from TransferLogRecord import TransferLogRecord
import re

CLIENTS_FILE = "Clients.txt"
TRANSFER_LOG_FILE = "TransferLog.txt"
SEP = "#//#"


class Client(Person):

    # ----------- Add New Client ----------
    @staticmethod
    def add_client_interactive():
     print("First name: ", end="")
     first_name = input().strip()

     print("Last name: ", end="")
     last_name = input().strip()

    # 📧 تحقق من الإيميل
     while True:
        print("Email: ", end="")
        email = input().strip()
        if Client._is_valid_email(email):
            break
        print("❌ Invalid email format. Please try again.")

    # ☎️ تحقق من رقم الهاتف
     while True:
        print("Phone: ", end="")
        phone = input().strip()
        if Client._is_valid_phone(phone):
            break
        print("❌ Invalid phone number. Must be 9 digits and start with 71/73/77/78.")

    # 🔢 تحقق من رقم الحساب (ما يتكرر)
     while True:
        print("Account Number: ", end="")
        account_number = input().strip()
        if not Client.is_client_exist(account_number):
            break
        print("❌ Account number already exists. Please try another.")

    # 💰 تحقق من الرصيد
     while True:
        print("Initial Balance: ", end="")
        balance = input().strip()
        try:
            balance = Client._is_valid_balance(balance)
            break
        except ValueError:
            print("❌ Invalid balance. Please enter a valid number.")

    # 🟢 إنشاء العميل بعد تحقق كل البيانات
     client = Client(
        Client.Mode.AddNew,
        first_name,
        last_name,
        email,
        phone,
        account_number,
        "0000",  # default pin
        float(balance)
    )
     client.save()
     print("✅ Client added successfully.")



    # ----------- Validation Helpers -----------
    @staticmethod
    def _is_valid_email(email: str) -> bool:
        return re.match(r"^[^@\s]+@[^@\s]+\.[a-zA-Z0-9]+$", email) is not None

    @staticmethod
    def _is_valid_phone(phone: str) -> bool:
        return re.match(r"^(71|73|77|78)\d{7}$", phone) is not None

    @staticmethod
    def _is_valid_balance(value) -> float:
        try:
            return float(value)
        except ValueError:
            raise ValueError("❌ Balance must be a numeric value.")

    # ----------- Modes -----------
    class Mode:
        Empty = 0
        Update = 1
        AddNew = 2

    def __init__(self, mode, first_name, last_name, email, phone,
                 account_number, pin_code, account_balance):
        # ✅ تحقق من القيم عند الإنشاء
        if email and not Client._is_valid_email(email):
            raise ValueError("❌ Invalid email format.")
        if phone and not Client._is_valid_phone(phone):
            raise ValueError("❌ Invalid phone number.")
        account_balance = Client._is_valid_balance(account_balance)

        super().__init__(first_name, last_name, email, phone)
        self._mode = mode
        self._account_number = account_number
        self._pin_code = pin_code
        self._account_balance = float(account_balance)
        self._marked_for_delete = False

    # ----------- Properties -----------
    @property
    def AccountNumber(self):
        return self._account_number

    @property
    def PinCode(self):
        return self._pin_code

    @PinCode.setter
    def PinCode(self, value):
        self._pin_code = value

    @property
    def AccountBalance(self):
        return self._account_balance

    @AccountBalance.setter
    def AccountBalance(self, value):
        self._account_balance = Client._is_valid_balance(value)

    @property
    def MarkedForDeleted(self):
        return self._marked_for_delete

    def is_empty(self):
        return self._mode == Client.Mode.Empty

    # ----------- File Handling -----------
    @staticmethod
    def _from_line(line):
        parts = line.strip().split(SEP)
        return Client(
            Client.Mode.Update,
            parts[0], parts[1], parts[2], parts[3],  # Person fields
            parts[4],  # AccountNumber
            parts[5],  # PinCode
            float(parts[6])  # Balance
        )

    @staticmethod
    def _to_line(client):
        return SEP.join([
            client._first_name,
            client._last_name,
            client._email,
            client._phone,
            client.AccountNumber,
            client.PinCode,
            str(client.AccountBalance)
        ])

    @staticmethod
    def _load_all():
        return [Client._from_line(ln) for ln in DataStore.read_clients() if ln.strip()]

    @staticmethod
    def _save_all(clients):
        lines = [Client._to_line(c) for c in clients if not c.MarkedForDeleted]
        DataStore.write_clients(lines)

    def _update(self):
        clients = Client._load_all()
        for i, c in enumerate(clients):
            if c.AccountNumber == self.AccountNumber:
                clients[i] = self
                break
        Client._save_all(clients)

    def _add_new(self):
        DataStore.add_client(Client._to_line(self))

    @staticmethod
    def _empty():
        return Client(Client.Mode.Empty, "", "", "", "", "", "", 0.0)

    # ----------- Public API -----------
    @staticmethod
    def find(account_number, pin_code: Optional[str] = None):
        for c in Client._load_all():
            if pin_code is None:
                if c.AccountNumber == account_number:
                    return c
            else:
                if c.AccountNumber == account_number and c.PinCode == pin_code:
                    return c
        return Client._empty()

    @staticmethod
    def is_client_exist(account_number):
        return not Client.find(account_number).is_empty()

    class SaveResults:
        FailedEmpty = 0
        Succeeded = 1
        FailedAccountExists = 2

    def save(self):
        if self._mode == Client.Mode.Empty:
            return Client.SaveResults.FailedEmpty

        if self._mode == Client.Mode.Update:
            self._update()
            return Client.SaveResults.Succeeded

        if self._mode == Client.Mode.AddNew:
            if Client.is_client_exist(self.AccountNumber):
                return Client.SaveResults.FailedAccountExists
            self._add_new()
            self._mode = Client.Mode.Update
            return Client.SaveResults.Succeeded

        return Client.SaveResults.FailedEmpty

    def transfer(self, amount, destination_client, username):
        amount = Client._is_valid_balance(amount)
        if amount > self.AccountBalance:
            return False
        self.withdraw(amount)
        destination_client.deposit(amount)

        line = Client._prepare_transfer_log(
            amount, self.AccountBalance, destination_client.AccountBalance,
            self.AccountNumber, destination_client.AccountNumber, username
        )
        DataStore.add_transfer(line)
        return True

    def delete(self):
        clients = Client._load_all()
        for c in clients:
            if c.AccountNumber == self.AccountNumber:
                c._marked_for_delete = True
                break
        Client._save_all(clients)
        empty = Client._empty()
        self.__dict__.update(empty.__dict__)
        return True

    @staticmethod
    def delete_by_account(account_number: str) -> bool:
        clients = Client._load_all()
        new_clients = [c for c in clients if c.AccountNumber != account_number]

        if len(new_clients) == len(clients):
            return False

        Client._save_all(new_clients)
        return True

    @staticmethod
    def get_add_new_client_object(account_number):
        return Client(Client.Mode.AddNew, "", "", "", "", account_number, "", 0.0)

    @staticmethod
    def get_all_clients():
        return Client._load_all()

    # ----------- Account Operations -----------
    def deposit(self, amount):
        self._account_balance += Client._is_valid_balance(amount)
        self.save()

    def withdraw(self, amount):
        amount = Client._is_valid_balance(amount)
        if amount > self._account_balance:
            return False
        self._account_balance -= amount
        self.save()
        return True

    @staticmethod
    def get_total_balances():
        return sum(c.AccountBalance for c in Client.get_all_clients())

    # ----------- Transfers -----------
    @staticmethod
    def _prepare_transfer_log(amount, src_after, dst_after, src_acc, dst_acc, username):
        rec = TransferLogRecord(
            datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
            src_acc,
            dst_acc,
            float(amount),
            float(src_after),
            float(dst_after),
            username
        )
        return rec.to_line()

    @staticmethod
    def get_transfers_log_list() -> List[TransferLogRecord]:
        lines = DataStore.read_transfers()
        out = []
        for ln in lines:
            if not ln.strip():
                continue
            try:
                out.append(TransferLogRecord.from_line(ln))
            except Exception:
                pass
        return out
        # ----------- Update Client Interactive -----------
    def update_interactive(self):
        print(f"Updating client [{self.AccountNumber}]")

        # First name
        print(f"First name [{self._first_name}]: ", end="")
        first_name = input().strip()
        if first_name:
            self._first_name = first_name

        # Last name
        print(f"Last name [{self._last_name}]: ", end="")
        last_name = input().strip()
        if last_name:
            self._last_name = last_name

        # 📧 Email
        while True:
            print(f"Email [{self._email}]: ", end="")
            email = input().strip()
            if not email:  # احتفظ بالقديم
                break
            if Client._is_valid_email(email):
                self._email = email
                break
            print("❌ Invalid email format. Please try again.")

        # ☎️ Phone
        while True:
            print(f"Phone [{self._phone}]: ", end="")
            phone = input().strip()
            if not phone:  # احتفظ بالقديم
                break
            if Client._is_valid_phone(phone):
                self._phone = phone
                break
            print("❌ Invalid phone number. Must be 9 digits and start with 71/73/77/78.")

        # 💰 Balance
        while True:
            print(f"Balance [{self.AccountBalance}]: ", end="")
            balance = input().strip()
            if not balance:  # احتفظ بالقديم
                break
            try:
                self._account_balance = Client._is_valid_balance(balance)
                break
            except ValueError:
                print("❌ Invalid balance. Please enter a valid number.")

        # 🟢 احفظ التحديثات
        self.save()
        print("✅ Client updated successfully.")
    @staticmethod
    def get_total_balances() -> float:
        """
    حساب إجمالي أرصدة جميع العملاء في النظا   م 
        Returns:
            float: مجموع أرصدة جميع العملاء
        """
        total = 0.0
        clients = Client.get_all_clients()
        for client in clients:
            total += client.AccountBalance
        return total