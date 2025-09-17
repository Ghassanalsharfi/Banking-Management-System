# DataStore.py
# مسؤول القراءة والكتابة من الملفات (Clients.txt و TransferLog.txt)

CLIENTS_FILE = "Clients.txt"           # نفس الملف في C++
TRANSFER_LOG_FILE = "TransferLog.txt"  # نفس الملف في C++
SEP = "#//#"                           # نفس الفاصل

class DataStore:

    # ============================
    # التعامل مع ملف العملاء
    # ============================
    @staticmethod
    def read_clients():
        """يرجع قائمة بكل أسطر العملاء من الملف"""
        try:
            with open(CLIENTS_FILE, "r", encoding="utf-8") as f:
                lines = f.readlines()
            return [line.strip() for line in lines]
        except FileNotFoundError:
            return []  # إذا الملف مش موجود يرجع قائمة فاضية

    @staticmethod
    def write_clients(lines):
        """يكتب كل العملاء في الملف (يمسح القديم)"""
        with open(CLIENTS_FILE, "w", encoding="utf-8") as f:
            for line in lines:
                f.write(line + "\n")

    @staticmethod
    def add_client(line):
        """يضيف عميل جديد (سطر) للملف"""
        with open(CLIENTS_FILE, "a", encoding="utf-8") as f:
            f.write(line + "\n")

    # ============================
    # التعامل مع ملف سجل التحويلات
    # ============================
    @staticmethod
    def read_transfers():
        """يرجع قائمة بكل أسطر التحويلات"""
        try:
            with open(TRANSFER_LOG_FILE, "r", encoding="utf-8") as f:
                lines = f.readlines()
            return [line.strip() for line in lines]
        except FileNotFoundError:
            return []

    @staticmethod
    def add_transfer(line):
        """يضيف عملية تحويل جديدة للملف"""
        with open(TRANSFER_LOG_FILE, "a", encoding="utf-8") as f:
            f.write(line + "\n")
