# -*- coding: utf-8 -*-
# ==============================
# Constants & Imports
# ==============================
from __future__ import annotations
from enum import Enum
from dataclasses import dataclass
from typing import List, Optional
import datetime
import os
from TransferLogRecord import TransferLogRecord
from Person import Person
from TransferLogRecord import TransferLogRecord
from Logger import Logger
# يجب أن تكون Class Person معرفة مسبقاً كما أرسلتها أنت:
# class Person: ...  (first_name, last_name, email, phone, Getfull_name...)

SEPARATOR = "#//#"
CLIENTS_FILE = "Clients.txt"
TRANSFER_LOG_FILE = "TransferLog.txt"
LOGIN_LOG_FILE = "LoginRegister.txt"

class Mode(Enum):
    EmptyMode = 0
    UpdateMode = 1
    AddNewMode = 2


class SaveResults(Enum):
    svFaildEmptyObject = 0
    svSucceeded = 1
    svFaildAccountNumberExists = 2


class Account(Person):
    # خصائص خاصة
    _mode: Mode
    _account_number: str
    _pin_code: str
    _account_balance: float
    _marked_for_delete: bool = False

    # ------------ البناء ------------
    def __init__(self, mode: Mode,
                 first_name: str, last_name: str, email: str, phone: str,
                 account_number: str, pin_code: str, account_balance: float):
        super().__init__(first_name, last_name, email, phone)
        self._mode = mode
        self._account_number = account_number
        self._pin_code = pin_code
        self._account_balance = float(account_balance)
        self._marked_for_delete = False

    # ------------ خواص عامة ------------
    def IsEmpty(self) -> bool:
        return self._mode == Mode.EmptyMode

    def MarkedForDeleted(self) -> bool:
        return self._marked_for_delete

    def AccountNumber(self) -> str:
        return self._account_number

    # PinCode property
    @property
    def PinCode(self) -> str:
        return self._pin_code

    @PinCode.setter
    def PinCode(self, value: str):
        self._pin_code = value

    # AccountBalance property
    @property
    def AccountBalance(self) -> float:
        return self._account_balance

    @AccountBalance.setter
    def AccountBalance(self, value: float):
        self._account_balance = float(value)

    # ------------ أدوات ملف العملاء (خاصة) ------------
    @staticmethod
    def _ensure_clients_file():
        if not os.path.exists(CLIENTS_FILE):
            with open(CLIENTS_FILE, "a", encoding="utf-8"):
                pass

    @staticmethod
    def _convert_line_to_account_object(line: str, sep: str = SEPARATOR) -> "Account":
        v = line.rstrip("\n").split(sep)
        # ترتيب الحقول مطابق لـ C++:
        # FirstName, LastName, Email, Phone, AccountNumber, PinCode, AccountBalance
        return Account(Mode.UpdateMode,
                       v[0], v[1], v[2], v[3],
                       v[4], v[5], float(v[6]))

    @staticmethod
    def _convert_account_object_to_line(acc: "Account", sep: str = SEPARATOR) -> str:
        return sep.join([
            acc.get_first_name(),
            acc.get_last_name(),
            acc.get_email(),
            acc.get_phone(),
            acc.AccountNumber(),
            acc.PinCode,
            f"{acc.AccountBalance}"
        ])

    @staticmethod
    def _load_clients_data_from_file() -> List["Account"]:
        Account._ensure_clients_file()
        res: List[Account] = []
        with open(CLIENTS_FILE, "r", encoding="utf-8") as f:
            for line in f:
                line = line.strip()
                if not line:
                    continue
                res.append(Account._convert_line_to_account_object(line))
        return res

    @staticmethod
    def _save_clients_data_to_file(accounts: List["Account"]) -> None:
        with open(CLIENTS_FILE, "w", encoding="utf-8") as f:
            for acc in accounts:
                if not acc.MarkedForDeleted():
                    f.write(Account._convert_account_object_to_line(acc) + "\n")

    def _update(self) -> None:
        v = Account._load_clients_data_from_file()
        for i, acc in enumerate(v):
            if acc.AccountNumber() == self.AccountNumber():
                v[i] = self
                break
        Account._save_clients_data_to_file(v)

    def _add_new(self) -> None:
        line = Account._convert_account_object_to_line(self)
        with open(CLIENTS_FILE, "a", encoding="utf-8") as f:
            f.write(line + "\n")

    @staticmethod
    def _get_empty_account_object() -> "Account":
        return Account(Mode.EmptyMode, "", "", "", "", "", "", 0.0)

    # ------------ سجلات التحويل (مطابقة للـ C++) ------------
    @staticmethod
    def _prepare_transfer_log_record(amount: float, dest_client: "Account",
                                     username: str, sep: str = SEPARATOR) -> str:
        ts = datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        return sep.join([
            ts,
            # المصدر/الوجهة
            dest_client._last_transaction_source if hasattr(dest_client, "_last_transaction_source") else "",  # احتياط
            dest_client.AccountNumber(),  # الوجهة
            f"{amount}",
            f"{dest_client._src_balance_after}" if hasattr(dest_client, "_src_balance_after") else "0",
            f"{dest_client._dest_balance_after}" if hasattr(dest_client, "_dest_balance_after") else "0",
            username
        ])

    def _register_transfer_log(self, amount: float, destination_client: "Account", username: str) -> None:
        # نستخدم Logger القياسي لنتطابق مع شاشة TransferLog
        Logger.LogTransfer(
            source_acc=self.AccountNumber(),
            dest_acc=destination_client.AccountNumber(),
            amount=amount,
            src_balance_after=self.AccountBalance,
            dest_balance_after=destination_client.AccountBalance,
            username=username
        )

    # ------------ أكشنات العميل ------------
    def Save(self) -> SaveResults:
        if self._mode == Mode.EmptyMode:
            return SaveResults.svFaildEmptyObject

        if self._mode == Mode.UpdateMode:
            self._update()
            return SaveResults.svSucceeded

        if self._mode == Mode.AddNewMode:
            if Account.IsClientExist(self._account_number):
                return SaveResults.svFaildAccountNumberExists
            self._add_new()
            self._mode = Mode.UpdateMode
            return SaveResults.svSucceeded

        return SaveResults.svFaildEmptyObject

    def Delete(self) -> bool:
        v = Account._load_clients_data_from_file()
        for acc in v:
            if acc.AccountNumber() == self.AccountNumber():
                acc._marked_for_delete = True
                break
        Account._save_clients_data_to_file(v)
        # reset self to empty like C++
        empty = Account._get_empty_account_object()
        self.__dict__.update(empty.__dict__)
        return True

    def Deposit(self, Amount: float) -> None:
        self._account_balance += float(Amount)
        self.Save()

    def Withdraw(self, Amount: float) -> bool:
        Amount = float(Amount)
        if Amount > self._account_balance:
            return False
        self._account_balance -= Amount
        self.Save()
        return True

    def Transfer(self, Amount: float, DestinationClient: "Account", UserName: str) -> bool:
        Amount = float(Amount)
        if Amount > self.AccountBalance:
            return False
        # نفس ترتيب C++: سحب من المصدر ثم إيداع للوجهة ثم تسجيل
        self.Withdraw(Amount)
        DestinationClient.Deposit(Amount)
        self._register_transfer_log(Amount, DestinationClient, UserName)
        return True

    # ------------ دوال ثابتة مطابقة ------------
    @staticmethod
    def Find(AccountNumber: str, PinCode: Optional[str] = None) -> "Account":
        Account._ensure_clients_file()
        with open(CLIENTS_FILE, "r", encoding="utf-8") as f:
            for line in f:
                acc = Account._convert_line_to_account_object(line)
                if PinCode is None:
                    if acc.AccountNumber() == AccountNumber:
                        return acc
                else:
                    if acc.AccountNumber() == AccountNumber and acc.PinCode == PinCode:
                        return acc
        return Account._get_empty_account_object()

    @staticmethod
    def IsClientExist(AccountNumber: str) -> bool:
        acc = Account.Find(AccountNumber)
        return not acc.IsEmpty()

    @staticmethod
    def GetAddNewClientObject(AccountNumber: str) -> "Account":
        return Account(Mode.AddNewMode, "", "", "", "", AccountNumber, "", 0.0)

    @staticmethod
    def GetClientsList() -> List["Account"]:
        return Account._load_clients_data_from_file()

    @staticmethod
    def GetTotalBalances() -> float:
        total = 0.0
        for c in Account.GetClientsList():
            total += c.AccountBalance
        return total

    @staticmethod
    def GetTransfersLogList() -> List[TransferLogRecord]:
        return Logger.GetTransfersLogList()
