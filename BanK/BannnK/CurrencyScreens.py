# CurrencyScreens.py
from Screen import Screen
from CurrencyExchangeService import CurrencyExchangeService
from InputValidator import InputValidator

class CurrencyScreens(Screen):
    @staticmethod
    def show():
      while True:
        Screen.draw_header("Currency Exchange")
        print("[1] List Currencies")
        print("[2] Find Currency")
        print("[3] Update Rate")
        print("[4] Currency Calculator")
        print("[5] Back")
        choice = input("Choose [1-5]: ")

        if choice == "1": CurrencyScreens.list_currencies()
        elif choice == "2": CurrencyScreens.find_currency()
        elif choice == "3": CurrencyScreens.update_rate()
        elif choice == "4": CurrencyScreens.currency_calculator()
        elif choice =="5":
            break

    @staticmethod
    def list_currencies():
        currencies = CurrencyExchangeService.get_all()
        for c in currencies:
            print(f"{c.code} - {c.name} ({c.country}) - Rate: {c.rate}")

    @staticmethod
    def find_currency():
        code = InputValidator.read_string("Currency Code: ")
        c = CurrencyExchangeService.find_by_code(code)
        if c.is_empty():
            print("❌ Currency not found.")
        else:
            print(f"{c.code} - {c.name} - Rate: {c.rate}")

    @staticmethod
    def update_rate():
        code = InputValidator.read_string("Currency Code: ")
        new_rate = InputValidator.read_float("New Rate: ")
        if CurrencyExchangeService.update_rate(code, new_rate):
            print("✅ Rate updated successfully.")
        else:
            print("❌ Currency not found.")

    @staticmethod
    def currency_calculator():
        amount = InputValidator.read_float("Amount: ")
        from_code = InputValidator.read_string("From Currency: ")
        to_code = InputValidator.read_string("To Currency: ")
        result = CurrencyExchangeService.convert(amount, from_code, to_code)
        print(f"✅ {amount} {from_code} = {result:.2f} {to_code}")
