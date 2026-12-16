class BudgetSystemErrors(Exception):
  "main class for budget management system exceptions"

class NotPositiveNumberError(BudgetSystemErrors):
  "Use it when User Enter a Negative or zero Value"


class DuplicatedExpensesException(BudgetSystemErrors):
  'Uses when you create expense with the same id of another expense'



class ExpenseNotFoundException(BudgetSystemErrors):
  'uses when system does not foud '