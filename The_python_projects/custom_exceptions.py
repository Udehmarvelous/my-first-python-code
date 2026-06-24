import logging

# ── Setup Logging ──
logging.basicConfig(
    level=logging.DEBUG,
    format="%(asctime)s - %(levelname)s - %(message)s",
    handlers=[
        logging.StreamHandler(),  # Console
        # logging.FileHandler("app.log"),  # File
    ],
)


# ── Custom Exception Classes ──
class InsufficientFundsError(Exception):
    def __init__(self, balance, amount):
        self.balance = balance
        self.amount = amount
        super().__init__(
            f"Cannot withdraw ₦{amount:,}. " f"Balance is only ₦{balance:,}."
        )


class InvalidAgeError(ValueError):
    pass


# ── Using Custom Exceptions ──
class BankAccount:
    def __init__(self, owner, balance=0):
        self.owner = owner
        self.balance = balance
        logging.info(f"Account created for {owner}")

    def withdraw(self, amount):
        logging.debug(f"Withdrawal attempt: ₦{amount:,}")
        if amount <= 0:
            raise ValueError("Amount must be positive")
        if amount > self.balance:
            raise InsufficientFundsError(self.balance, amount)
        self.balance -= amount
        logging.info(f"Withdrew ₦{amount:,}. Balance: ₦{self.balance:,}")
        return self.balance


acc = BankAccount("Emeka", 50000)
try:
    acc.withdraw(20000)
    acc.withdraw(40000)  # This will fail
except InsufficientFundsError as e:
    logging.error(str(e))
