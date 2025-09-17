# CurrencyExchangeService.py
import os
from Currency import Currency
# from ErrorHandler import ErrorHandler

class CurrencyExchangeService:
    _file_path = "currencies.txt"

    @staticmethod
    def _load_currencies():
        currencies = []
        if not os.path.exists(CurrencyExchangeService._file_path):
            return currencies
        with open(CurrencyExchangeService._file_path, "r", encoding="utf-8") as f:
            for line in f:
                if line.strip():
                    currencies.append(Currency.from_line(line))
        return currencies

    @staticmethod
    def _save_currencies(currencies):
        with open(CurrencyExchangeService._file_path, "w", encoding="utf-8") as f:
            for c in currencies:
                f.write(c.to_line() + "\n")

    @staticmethod
    def get_all():
        return CurrencyExchangeService._load_currencies()

    @staticmethod
    def find_by_code(code):
        code = code.upper()
        for c in CurrencyExchangeService._load_currencies():
            if c.code == code:
                return c
        return Currency("", "", "", 0)

    @staticmethod
    def find_by_country(country):
        for c in CurrencyExchangeService._load_currencies():
            if c.country.lower() == country.lower():
                return c
        return Currency("", "", "", 0)
    

    @staticmethod
    def update_rate(code, new_rate):
        currencies = CurrencyExchangeService._load_currencies()
        for c in currencies:
            if c.code == code.upper():
                c.update_rate(new_rate)
                CurrencyExchangeService._save_currencies(currencies)
                return True
        return False

    @staticmethod
    def convert(amount, from_code, to_code):
        from_currency = CurrencyExchangeService.find_by_code(from_code)
        to_currency = CurrencyExchangeService.find_by_code(to_code)

        if from_currency.is_empty() or to_currency.is_empty():
            print("Currency not found")
            return 

        # التحويل: المبلغ بالدولار → إلى العملة الثانية
        usd_amount = amount / from_currency.rate
        return usd_amount * to_currency.rate
