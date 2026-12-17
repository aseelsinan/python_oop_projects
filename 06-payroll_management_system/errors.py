class PayrollSystemErrors(Exception):
  'Base Error For The payroll System'

class DplicatedEmployeeError(PayrollSystemErrors):
  'Uses When You try to add employee with existing id'

class EmployeeNotFoundError(PayrollSystemErrors):
  'Raised when you search for Employe and he is not found'