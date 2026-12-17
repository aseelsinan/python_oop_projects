from dataclasses import dataclass, field
from errors import (
    AccountNotFoundError,
    DuplicatedAccountError,
    InsufficientBalanceError,
    SameAccountTransferError,
    TransactionSystemBaseError,
)
from helper_methods import validate_account_id, validate_positive_number


@dataclass
class Account:
    acc_no: int
    name: str
    balance: float = 0.0
    transactions: list[str] = field(default_factory=list)

    def __post_init__(self):
        self.acc_no = validate_account_id(self.acc_no)
        if not isinstance(self.name, str) or not self.name.strip():
            raise ValueError("Please enter a valid non-empty customer name.")
        self.name = self.name.strip()
        self.balance = float(validate_positive_number(self.balance, allow_zero=True))
        if not isinstance(self.transactions, list):
            raise TypeError("Transactions must be a list.")


class AccountOperations:
    @staticmethod
    def deposit(account: Account, amount: float) -> None:
        amount = validate_positive_number(amount)
        account.balance += amount
        account.transactions.append(f"Deposited: +{amount:.2f}")

    @staticmethod
    def withdraw(account: Account, amount: float) -> None:
        amount = validate_positive_number(amount)
        if amount > account.balance:
            raise InsufficientBalanceError("Insufficient balance for this withdrawal.")
        account.balance -= amount
        account.transactions.append(f"Withdrew: -{amount:.2f}")

    @staticmethod
    def transfer(sender: Account, receiver: Account, amount: float) -> None:
        if sender.acc_no == receiver.acc_no:
            raise SameAccountTransferError("Cannot transfer money to the same account.")
        amount = validate_positive_number(amount)
        if amount > sender.balance:
            raise InsufficientBalanceError("Insufficient balance for this transfer.")

        sender.balance -= amount
        receiver.balance += amount

        sender.transactions.append(f"Transferred -{amount:.2f} to Account #{receiver.acc_no}")
        receiver.transactions.append(f"Received +{amount:.2f} from Account #{sender.acc_no}")


class TransactionManagementSystem:
    def __init__(self):
        self.accounts: dict[int, Account] = {}

    def get_account(self, account_id: int) -> Account:
        account_id = validate_account_id(account_id)
        account = self.accounts.get(account_id)
        if account is None:
            raise AccountNotFoundError(f"No account found with ID {account_id}.")
        return account

    def get_all_accounts(self) -> list[Account]:
        return list(self.accounts.values())

    def create_account(self, account: Account) -> None:
        if account.acc_no in self.accounts:
            raise DuplicatedAccountError(f"Account with ID {account.acc_no} already exists.")
        self.accounts[account.acc_no] = account

    def deposit_money(self, account_id: int, amount: float) -> None:
        account = self.get_account(account_id)
        AccountOperations.deposit(account, amount)

    def withdraw_money(self, account_id: int, amount: float) -> None:
        account = self.get_account(account_id)
        AccountOperations.withdraw(account, amount)

    def transfer_money(self, sender_id: int, receiver_id: int, amount: float) -> None:
        sender = self.get_account(sender_id)
        receiver = self.get_account(receiver_id)
        AccountOperations.transfer(sender, receiver, amount)

    def get_transactions_history(self, account_id: int) -> list[str]:
        account = self.get_account(account_id)
        return account.transactions

    def check_balance(self, account_id: int) -> float:
        account = self.get_account(account_id)
        return account.balance


def print_accounts_table(accounts: list[Account]) -> None:
    if not accounts:
        print("No accounts registered yet.")
        return
    print(f"\n{'Account No':<12} | {'Name':<18} | {'Balance':<12}")
    print("-" * 48)
    for account in accounts:
        print(f"{account.acc_no:<12} | {account.name:<18} | {account.balance:<12.2f}")
    print()


def main():
    system = TransactionManagementSystem()
    while True:
        print("\n################# Transaction Management System #################")
        print("1. Create Account")
        print("2. Deposit Money")
        print("3. Withdraw Money")
        print("4. Transfer Money")
        print("5. View Transactions History")
        print("6. Check Balance")
        print("7. View All Accounts")
        print("8. Exit")
        choice = input("Enter a choice (1-8): ").strip()

        try:
            if choice == "1":
                acc_no = int(input("Enter Account ID: "))
                name = input("Enter Customer Name: ")
                balance = float(input("Enter Initial Balance: "))
                transactions = [f"Account opened with balance: {balance:.2f}"]
                account = Account(acc_no, name, balance, transactions)
                system.create_account(account)
                print("Account created successfully.")

            elif choice == "2":
                acc_no = int(input("Enter Account ID: "))
                amount = float(input("Enter Amount to Deposit: "))
                system.deposit_money(acc_no, amount)
                print("Amount deposited successfully.")

            elif choice == "3":
                acc_no = int(input("Enter Account ID: "))
                amount = float(input("Enter Amount to Withdraw: "))
                system.withdraw_money(acc_no, amount)
                print("Amount withdrawn successfully.")

            elif choice == "4":
                sender_id = int(input("Enter Sender Account ID: "))
                receiver_id = int(input("Enter Receiver Account ID: "))
                amount = float(input("Enter Amount to Transfer: "))
                system.transfer_money(sender_id, receiver_id, amount)
                print("Transfer completed successfully.")

            elif choice == "5":
                acc_no = int(input("Enter Account ID: "))
                history = system.get_transactions_history(acc_no)
                print(f"\n--- Transaction History for Account #{acc_no} ---")
                for item in history:
                    print(f"- {item}")

            elif choice == "6":
                acc_no = int(input("Enter Account ID: "))
                balance = system.check_balance(acc_no)
                print(f"Current Balance for Account #{acc_no}: {balance:.2f}")

            elif choice == "7":
                accounts = system.get_all_accounts()
                print_accounts_table(accounts)

            elif choice == "8":
                print("Exiting Program...")
                break

            else:
                print("Invalid choice. Please enter a number from 1 to 8.")

        except (TransactionSystemBaseError, TypeError, ValueError) as err:
            print(f"[Error]: {err}")


if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        print("\nProgram interrupted by user. Goodbye!")
