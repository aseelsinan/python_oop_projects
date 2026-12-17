class TransactionSystemBaseError(Exception):
    """Base exception for all transaction system errors."""


class InvalidAmountError(TransactionSystemBaseError):
    """Raised when an amount or ID is invalid (e.g., negative or zero)."""


class DuplicatedAccountError(TransactionSystemBaseError):
    """Raised when attempting to create an account with an existing ID."""


class AccountNotFoundError(TransactionSystemBaseError):
    """Raised when an account ID does not exist."""


class InsufficientBalanceError(TransactionSystemBaseError):
    """Raised when account balance is insufficient for withdrawal or transfer."""


class SameAccountTransferError(TransactionSystemBaseError):
    """Raised when sender and receiver accounts are the same."""
