# Logger.py
# ???? ?????? ?????? ??????? ?????? ?????? ?? ????? ???? (??? C++)

import datetime
import os

# ??? ??????? ???????? ???????? ?? ???? C++
SEP = "#//#"
TRANSFER_LOG_FILE = "TransferLog.txt"
LOGIN_LOG_FILE = "LoginRegister.txt"


class Logger:
    @staticmethod
    def log_transfer(source_acc, dest_acc, amount,
                     src_balance_after, dest_balance_after,
                     username):
        
        ts = datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")

        line = SEP.join([
            ts,
            source_acc,
            dest_acc,
            str(amount),
            str(src_balance_after),
            str(dest_balance_after),
            username
        ])

        with open(TRANSFER_LOG_FILE, "a", encoding="utf-8") as f:
            f.write(line + "\n")

    @staticmethod
    def get_transfers_log_list():
       
        if not os.path.exists(TRANSFER_LOG_FILE):
            return []

        with open(TRANSFER_LOG_FILE, "r", encoding="utf-8") as f:
            lines = [line.strip() for line in f if line.strip()]
        return lines

    # ----------------- ??? ????? ?????? -----------------
    @staticmethod
    def log_login(username, password, permissions):
       
        ts = datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")

        line = SEP.join([
            ts,
            username,
            password,
            str(permissions)
        ])

        with open(LOGIN_LOG_FILE, "a", encoding="utf-8") as f:
            f.write(line + "\n")

    @staticmethod
    def get_login_register_list():
       
        if not os.path.exists(LOGIN_LOG_FILE):
            return []

        with open(LOGIN_LOG_FILE, "r", encoding="utf-8") as f:
            lines = [line.strip() for line in f if line.strip()]
        return lines
