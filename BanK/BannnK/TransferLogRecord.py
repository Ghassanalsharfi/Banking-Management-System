# نفس الملفات والفاصل المستخدم في C++
CLIENTS_FILE = "Clients.txt"
TRANSFER_LOG_FILE = "TransferLog.txt"
SEP = "#//#"


class TransferLogRecord:
    def __init__(self, DateTime, SourceAccountNumber, DestinationAccountNumber,
                 Amount, srcBalanceAfter, destBalanceAfter, UserName):
        self.DateTime = DateTime
        self.SourceAccountNumber = SourceAccountNumber
        self.DestinationAccountNumber = DestinationAccountNumber
        self.Amount = Amount
        self.srcBalanceAfter = srcBalanceAfter
        self.destBalanceAfter = destBalanceAfter
        self.UserName = UserName

    @staticmethod
    def from_line(line):
        """
        يحول السطر من الملف إلى كائن TransferLogRecord
        ترتيب البيانات في الملف مثل C++:
        [0] التاريخ والوقت
        [1] الحساب المرسل
        [2] الحساب المستلم
        [3] المبلغ
        [4] رصيد المرسل بعد التحويل
        [5] رصيد المستلم بعد التحويل
        [6] اسم المستخدم
        """
        parts = line.strip().split(SEP)
        return TransferLogRecord(
            parts[0],   # التاريخ والوقت
            parts[1],   # الحساب المرسل
            parts[2],   # الحساب المستلم
            float(parts[3]),  # المبلغ
            float(parts[4]),  # رصيد المرسل بعد التحويل
            float(parts[5]),  # رصيد المستلم بعد التحويل
            parts[6]    # اسم المستخدم
        )

    def to_line(self):
        """
        يحول الكائن إلى نص لتخزينه في الملف
        """
        return SEP.join([
            self.DateTime,
            self.SourceAccountNumber,
            self.DestinationAccountNumber,
            str(self.Amount),
            str(self.srcBalanceAfter),
            str(self.destBalanceAfter),
            self.UserName
        ])

    def __str__(self):
        """
        للعرض المباشر عند الطباعة
        """
        return (f"[{self.DateTime}] From: {self.SourceAccountNumber} "
                f"-> To: {self.DestinationAccountNumber}, "
                f"Amount: {self.Amount}, "
                f"SrcBalAfter: {self.srcBalanceAfter}, "
                f"DstBalAfter: {self.destBalanceAfter}, "
                f"User: {self.UserName}")
