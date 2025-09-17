class Currency:
    SEP = "#//#"

    def __init__(self, country, code, name, rate):
        self.country = country.strip('"')
        self.code = code
        self.name = name.strip('"')
        self.rate = float(rate)

    @staticmethod
    def from_line(line):
        parts = line.strip().split(Currency.SEP)
        if len(parts) != 4:
            raise ValueError(f"Invalid line: {line}")
        return Currency(*parts)

    def to_line(self):
        return Currency.SEP.join([
            self.country,
            self.code,
            self.name,
            f"{self.rate:.6f}"
        ])

    def is_empty(self):
        return self.code == "" or self.rate == 0

    def update_rate(self, new_rate):
        try:
            self.rate = float(new_rate)
        except ValueError:
            raise ValueError(f"? Invalid rate: {new_rate}")

    def __repr__(self):
        return f"<{self.code}: {self.rate}>"
