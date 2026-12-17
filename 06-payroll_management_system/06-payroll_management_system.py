from dataclasses import dataclass, field
from decimal import ROUND_HALF_UP, Decimal

from errors import DplicatedEmployeeError, EmployeeNotFoundError, PayrollSystemErrors
from helper_mehtods import id_checker, positive_number_checker


@dataclass
class Employee:
  emp_id:int
  name:str
  basic_salary:float=field(default=Decimal('0.00'))
  alownance:float =field(default=Decimal('0.00'),init=False)
  deduction:float =field(default=Decimal('0.00'),init=False)
  def __post_init__(self):
    self.emp_id=id_checker(self.emp_id)

    if not isinstance(self.name,str) or not self.name.strip():
      raise TypeError('Name Dose not be empty please enter Valid name ')
    self.name=self.name.strip()

  @property
  def net_salary(self)->Decimal:
    return Decimal(self.basic_salary+positive_number_checker(self.alownance)-positive_number_checker(self.deduction)).quantize(Decimal("0.1"),rounding=ROUND_HALF_UP)

class PayrollSystem:
  def __init__(self):
    self.employees:dict[int,Employee]={}

  def get_employe(self,emp_id) -> Employee:
    employee=self.employees.get(id_checker(emp_id))
    if not employee:
      raise EmployeeNotFoundError('Employee with this id not found')
    return employee

  def add_employe(self,employe:Employee)->None:
    if employe.emp_id in self.employees:
      raise DplicatedEmployeeError('There is an employee with this id')
    self.employees[employe.emp_id]=employe

  def calculate_salary(self,emp_id:int)->Decimal:
    employee=self.get_employe(emp_id)

    employee.alownance=Decimal(input('Enter Employee Allownance : '))
    employee.deduction=Decimal(input('Enter Employee Deduction : '))
    return employee.net_salary


  def view_salary(self,emp_id)->None:
    emp_id=id_checker(emp_id)
    employee=self.get_employe(emp_id)
    print('######## Salary Deatials ########')
    print(f"{'ID':<8}{'name':<14}{'basic salary':<14}{'alownance':<14}{'deduction':<14}{'net_salary':<14}")
    print('#'*80)
    print(f"{employee.emp_id:<8}{employee.name:<14}{employee.basic_salary:<14}{employee.alownance:<14}{employee.deduction:<14}{employee.net_salary:<14}")

  def update_employe(self,emp_id,name,basic_salary)->Employee:
    emp_id=id_checker(emp_id)
    employee=self.get_employe(emp_id)
    employee.name=name
    employee.basic_salary=basic_salary
    return Employee

  def delete_employee(self,emp_id)->Employee:
    emp_id=id_checker(emp_id)
    employee=self.get_employe(emp_id)
    self.employees.pop(emp_id)
    return employee


  def get_all_employees(self)->list[Employee]:
    if not self.employees:
      raise EmployeeNotFoundError('There is no employee in system please add one ')
    return list(self.employees.values())



def make_table(employees:list[Employee]):
    
    print('######## Salary Deatials ########')
    print(f"{'ID':<8}{'name':<14}{'basic salary':<14}{'alownance':<14}{'deduction':<14}{'net_salary':<14}")
    print('#'*80)
    for employee in employees:
      print(f"{employee.emp_id:<8}{employee.name:<14}{employee.basic_salary:<14}{employee.alownance:<14}{employee.deduction:<14}{employee.net_salary:<14}")




def main():
  payroll_system=PayrollSystem()
  while True:
    print("############ Welcome To Payroll Management System ############")
    print('1. Add Employee')
    print('2. Calculate Salary')
    print('3.View Salary')
    print('4.Update Employee')
    print('5.Delete Employee')
    print('6.Display All Employees')
    print('7.Exit')
    choice =input("Please Enter Number 1-7 : ")

    try:
      if choice=='1':
        emp_id=int(input('Enter Employee ID : '))
        name=input('Enter Employee Name : ')
        basic_salary=Decimal(input("Enter Basic Salary : "))
        employee=Employee(emp_id,name,basic_salary)
        payroll_system.add_employe(employee)
        
      elif choice=='2':
        emp_id=int(input('Enter Employee ID : '))
        print(payroll_system.calculate_salary(emp_id))

      elif choice=='3':
        emp_id=int(input('Enter Employee ID : '))
        payroll_system.view_salary(emp_id)


      elif choice=='4':
        emp_id=int(input('Enter Employee ID : '))
        name=input('Enter Employee Name : ')
        basic_salary=Decimal(input("Enter Basic Salary : "))
        payroll_system.update_employe(emp_id,name,basic_salary)
        print(f'Employee Updated Succesffully new data {payroll_system.get_employe(emp_id)}')
      elif choice=='5':
        emp_id=int(input('Enter Employee ID : '))
        payroll_system.delete_employee(emp_id)
        print('Employee Deleted Successfully')
      elif choice=='6':
        make_table(payroll_system.get_all_employees())
      elif choice=='7':
        print('Exiting Program ....')
        break
      else:
        print('Wrong Choice Please Choose From 1-7')
    except (PayrollSystemErrors,ValueError) as err:
      print(err)


if __name__=='__main__':
  try:
    main()
  except KeyboardInterrupt as err:
    print(err)


