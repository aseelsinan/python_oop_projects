class Employee:
  def __init__(self,emp_id:int,name:str,dept:str ,salary:float)->None:
    self.emp_id=emp_id
    self.name=name
    self.dept=dept
    self.salary=salary


  # Dislapy all Employes
  def display(self):
    print(f'{self.emp_id}\t{self.name}\t{self.dept}\t{self.salary}')


class EmployeeManagemntSystem:
  def __init__(self)->None:
    self.employees=[]

# Add Employee
  def add_employee(self)->None:
    
    emp_id=int(input("Enter Employe ID : "))
    checker=self.search_employe(emp_id)
    if(checker):
      print('there is an employee with this id')
      return

    name=input('Enter Name : ')
    dept=input('Enter Dept : ')
    salary=float(input('Enter Salary : '))
    employee=Employee(emp_id,name,dept,salary)
    self.employees.append(employee)
    print('Employe Added Successfully ✅')



  def display_employees(self)->None:
    if not self.employees:
      print('Employee Not Found ❌')
      return
    print('\n ID\tName\tDepartment\tSalary\n')
    print('-'*25)
    for employee in self.employees:
      employee.display()

  def search_employe(self,emp_id:int)->Employee:
    if not emp_id:
      print('There is no Employee with this ID ❌')
      return None
    for employee in self.employees:
      if emp_id==employee.emp_id:
        print(f'Employee {employee.name} found ✅\n')
        self.display_employees()
        return employee


  def update_employee(self,emp_id:int)->None:
      for employee in self.employees:
         if emp_id==employee.emp_id:
           employee.name=input('Enter Name : ')
           employee.dept=input('Enter Dept : ')
           employee.salary=float(input('Enter Salary : '))
           print('employee updated successfully')
           return
         print('Employee not found')
        

  def delete_employee(self,emp_id:int)->None:
      for employee in self.employees:
         if emp_id==employee.emp_id:
           self.employees.remove(employee)
           print('employee removed successfully')
           return
         print('Employee not found')



ems=EmployeeManagemntSystem()

while True:
  print('\n========== Welcome To Employee management System==========')
  print('1.Add Employee')
  print('2.Display Employees')
  print('3.Search Employee')
  print('4.Update Employee')
  print('5.Delete Employee')
  print('6.Exit')
  choice =int(input('Enter Your Choice : '))

  if choice==1:
    ems.add_employee()
  elif choice==2:
    ems.display_employees()
  elif choice==3:
    emp_id=int(input('Enter Employee ID : '))
    ems.search_employe(emp_id)
  elif choice==4:
    emp_id=int(input('Enter Employee ID : '))
    ems.update_employee(emp_id)
  elif choice==5:
    emp_id=int(input('Enter Employee ID : '))
    ems.delete_employee(emp_id)
  elif choice==6:
    print('Exiting Program')
    break
  else:
    print('Wrong Choice Choose From 1 - 6')
    