import json
import hashlib
from datetime import datetime


def hash_pin(pin):
    return hashlib.sha256(pin.encode()).hexdigest()


class ATMAccount:
    def __init__(self, name, pin, balance=0):
        self.name = name
        self.pin_hash = hash_pin(pin)
        self.balance = balance
        self.transactions = []

    def verify_pin(self, pin):
        return hash_pin(pin) == self.pin_hash

    def deposit(self, amount):
        if amount <= 0:
            raise ValueError("Amount must be positive")
        self.balance += amount
        self._log("DEPOSIT", amount)
        return self.balance

    def withdraw(self, amount):
        if amount <= 0:
            raise ValueError("Amount must be positive")
        if amount > self.balance:
            raise ValueError("Insufficient funds")
        self.balance -= amount
        self._log("WITHDRAWAL", amount)
        return self.balance

    def _log(self, type_, amount):
        self.transactions.append(
            {
                "type": type_,
                "amount": amount,
                "balance": self.balance,
                "time": datetime.now().strftime("%Y-%m-%d %H:%M"),
            }
        )

    def get_statement(self):
        print(f"{'='*45}")
        print(f"  Account: {self.name}")
        print(f"  Balance: ₦{self.balance:,.2f}")
        print(f"{'='*45}")
        for t in self.transactions[-5:]:  # Last 5
            print(f"  {t['time']} | {t['type']:<12} | ₦{t['amount']:>10,.2f}")
        print(f"{'='*45}")


# ── Demo ──
account = ATMAccount("Emeka Okafor", "1234", 50000)
account.deposit(25000)
account.withdraw(10000)
account.withdraw(15000)
account.get_statement()
print(f"Final Balance: ₦{account.balance:,.2f}")
