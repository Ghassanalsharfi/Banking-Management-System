from Client import Client
from TransferLogRecord import TransferLogRecord
from AuthService import AuthService  # 🟢 لمعرفة المستخدم الحالي
from typing import List


class TransactionService:

    @staticmethod
    def deposit(account_number: str, amount: float) -> bool:
        c = Client.find(account_number)
        if c.is_empty():
            return False
        c.deposit(amount)
        return True

    @staticmethod
    def withdraw(account_number: str, amount: float) -> bool:
        c = Client.find(account_number)
        if c.is_empty():
            return False
        return c.withdraw(amount)

    @staticmethod
    def total_balances() -> float:
        # ✅ تعديل الاسم الصحيح
        return Client.get_total_balances()

    @staticmethod
    def transfer(src_account: str, dst_account: str, amount: float) -> bool:
        """
        التحويل بين حسابين باستخدام اسم المستخدم الحالي من AuthService
        """
        src = Client.find(src_account)
        dst = Client.find(dst_account)

        if src.is_empty() or dst.is_empty():
            return False

        # 🟢 جلب اسم المستخدم من AuthService بدل تمريره يدوي
        username = AuthService.current_user.username if AuthService.current_user else "system"

        return src.transfer(amount, dst, username)

    @staticmethod
    def transfer_log() -> List[TransferLogRecord]:
        return Client.get_transfers_log_list()