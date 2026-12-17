from dataclasses import dataclass

from exceptions import (
  BudgetSystemErrors,
  DuplicatedExpensesException,
  ExpenseNotFoundException,
  )
from helper_methods import positive_exepneses_checker


@dataclass
class Expense:
  eid:int
  name:str
  category:str
  amount:float
  def __post_init__(self) ->None:
    if  not isinstance(self.eid,int) or isinstance(self.eid,bool):
      raise TypeError('eid most be an integer number')
    if not isinstance(self.name,str):
      raise TypeError('name most be string')
    if not isinstance(self.category,str):
      raise TypeError('Category Most be a string')
    
    self.amount=positive_exepneses_checker(self.amount)
    self.name=self.name.strip()
    self.category=self.category.strip()
    if self.eid <=0:
      raise ValueError('eid most be greater than 0')
    if not self.name:
      raise ValueError('name cannot be empty')
    if not self.category:
      raise ValueError('Category cannot be empty')


    
class BudgetManagementSystem:
  def __init__(self):
    self.expenses:dict[int,Expense]={}
    self.budget:float=0.0

  def get_expense(self, eid: int) -> Expense:
        expense = self.expenses.get(eid)
        if not expense:
            raise ExpenseNotFoundException(f"Expense with ID {eid} not found")
        return expense



  def set_budget(self,money:float):
    money=positive_exepneses_checker(money)
    self.budget=money
    print('Budget Added Succefully')

    
  def add_expense(self,expense:Expense)->None:
    if expense.eid in self.expenses:
      raise DuplicatedExpensesException("there is another expense with this id")
    self.expenses[expense.eid]=expense


  def display_all_expenses(self)->list[Expense]:
    if not self.expenses:
      raise ExpenseNotFoundException('There are no expenses recorded')
    return list(self.expenses.values())


  def total_expenses(self)->float:
    return sum(expense.amount for expense in self.expenses.values())
  
  def remainig_budget(self)->float:
    return self.budget-self.total_expenses()



  def budget_report(self):
    total=self.total_expenses()
    remaining=self.remainig_budget()
    print('===== Budget Report =====')
    print(f'Buget Amount {self.budget:.2f}')
    print(f'Total Expense {total:.2f}')
    print(f'Remaining Budget {remaining:.2f}')
    print('#'*50)

    if remaining>0:
      print('Budget Under Control')
    elif remaining==0:
      print('Budget Fully Utilized')
    else:
      print('Budget Exceeded')


  def delete_expense(self,eid:int):
    
    self.get_expense(eid)
    return self.expenses.pop(eid)

  

def make_table(expeses:list[Expense]):
  if not expeses:
    raise ExpenseNotFoundException('There Are No Expenses')
  print(f'{'EID':<7} {'name':<12} {'category':<12} {'amount':<10}')
  print('#'*50)
  for  expense in expeses:
    print(f'{expense.eid:<7} {expense.name:<12} {expense.category:<12} {expense.amount:<10}')
  


def main():
  system=BudgetManagementSystem()
  while True:
      print('==========Welcome To Budget Management System==========')
      print('1. Set Budget')
      print('2. Add Expense')
      print('3. View Expenses')
      print('4. Total Expenses')
      print('5. Check Remaining Budget')
      print('6. Budget Status Report')
      print('7. Delete Expense')
      print('8. Exit')
      choice =input('Enter A Number To Start : ')

      try:
        if choice=='1':
          money=float(input('Enter your budget : '))
          system.set_budget(money)

        elif choice=='2':
          eid=int(input('Enter Expense ID : '))
          name=input('Enter Expense Name : ')
          category=input('Enter Expense Category : ')
          amount=float(input('Enter Expense Amount : '))
          expense=Expense(eid,name,category,amount)
          system.add_expense(expense)

        elif choice=='3':
          expense= system.display_all_expenses()
          make_table(expense)

        elif choice =='4':
          total=system.total_expenses()
          print(f'Total Expenses = {total}')

        elif choice=='5':
          remaining=system.remainig_budget()
          print(f'Remaining = {remaining}')

        elif choice=='6':
          system.budget_report()

        elif choice=='7':
          eid=int(input('Enter Expense ID'))
          system.delete_expense(eid)
          print('Expense Deleted Successfullt')

        elif choice=='8':
          print('Exiting Program ...')
          break
        else:
          print('worng choice choose number from 1 to 8')
      except (ValueError,BudgetSystemErrors) as err:
        print(err)


if __name__=='__main__':
  try:
    main()
  except KeyboardInterrupt as err:
    print(err)