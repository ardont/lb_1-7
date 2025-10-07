
def user_register_Employee():
    while 0==0:
        user=list(map(str,input('через пробел введите id, name').split()))
        if len(user)==2: return Employee(user[0], user[1])
        print('попробуйте ввести 2 значения через пробел')
    

def user_register_Manager():
    while 0==0:
        user=list(map(str,input('через пробел введите id, name, department').split()))
        if len(user)==3: return Manager(user[0], user[1], user[2])
        print('попробуйте ввести 3 значения через пробел')

def user_register_Technician():
    while 0==0:
        user=list(map(str,input('через пробел введите id, name, specialization').split()))
        if len(user)==3: return Technician(user[0], user[1], user[2])
        print('попробуйте ввести 3 значения через пробел')

def user_register_TechManager():
    while 0==0:
        user=list(map(str,input('через пробел введите id, name, department, specialization').split()))
        if len(user)==4: return TechManager(user[0], user[1], user[2], user[3])
        print('попробуйте ввести 4 значения через пробел')   

    

class Employee:
    def __init__(self,id, name ):
        self.name=name
        self.id=id

    def get_info(self):
        return f'id:  {self.id}  имя:  {self.name} '

class Manager(Employee):
    def __init__(self, id, name, department):
        super().__init__(id, name)
        self.department=department
        
    def manage_project(self):
         return f'{self.name} управляет в отделе {self.department}'
    
class Technician(Employee):
    def __init__(self, id, name, specialization):
        super().__init__(id, name)
        self.specialization=specialization

    def perform_maintenance(self):
        return f'{self.name} выполняет техническое обслуживание по специализации: {self.specialization}'
    
class TechManager(Manager, Technician):
    def __init__(self, id, name, department, specialization):
        Employee.__init__(self, id, name)
        self.department=department
        self.specialization = specialization
        self.team = []
        
    def add_employee(self, employee):
        self.team.append(employee)
        return f'теперь {employee.name} в дружине {self.department} под именем славного руководителя {self.name}'
    def recursive_team_info(self, level=0):
        indent = '  ' * level
        if level > 0: prefix='=>'
        else: prefix=''
        team_info = f'{indent}{prefix}Команда {self.name} (уровень {level}):\n'
        for employee in self.team:
            team_info += f'{indent}  - {employee.get_info()}\n'
            if hasattr(employee, 'team') and employee.team and hasattr(employee, 'recursive_team_info'):
                team_info += employee.recursive_team_info(level + 1)
        return team_info


    def get_team_info(self):
        if not self.team:
            print(f'у {self.name} люди закончились или их не было...')
            if (int(input('добавим новых?да(1)\нет(любая клавиша)')))==1:
                
                while 0==0:
                    #try:

                        n=str(input('кого добавим? (1.Employee/2.Manager/3.Technician/4.TechManager)'))
                        if n=='1': 
                            print(self.add_employee(user_register_Employee()))
                            
                        
                        elif n=='2':
                            print(self.add_employee(user_register_Manager()))
                        elif n=='3':
                            print(self.add_employee(user_register_Technician()))
                        elif n=='4':
                            print(self.add_employee(user_register_TechManager()))
                        else:
                            print('вы напутали, для выбора статуса сотрудника нужно ввести число [1-4]')
                        print(self.get_team_info())
                        if str(input('добавим человека? ((1).да/(любая другая клавиша).нет)'))!='1':
                            break

                    #except ValueError:
                        # я когда изменил с  n=int() на  n=str() ошибки закончились
                      #  print('все поломали, а почему?')
                       # print('вы напутали, для выбора статуса сотрудника нужно ввести число [1-4]')
        if str(input('посмотреть рекурсивно всех сотрудников(1)\посмотреть команду(любая другая клавиша)'))=='1':
            self.recursive_team_info()                
        team_info = f"Команда {self.name}:\n"
        for employee in self.team:
            team_info += f"  - {employee.get_info()}\n"
        return team_info



                
# ===== ТЕСТИРОВАНИЕ ВСЕХ ФУНКЦИЙ =====
if __name__ == "__main__":
    print("=== ТЕСТИРОВАНИЕ СИСТЕМЫ УПРАВЛЕНИЯ СОТРУДНИКАМИ ===\n")
    
    # 1. Тестируем создание сотрудников разных типов
    print("1. СОЗДАЕМ СОТРУДНИКОВ РАЗНЫХ ТИПОВ:")
    emp1 = Employee("001", "Иван Иванов")
    manager1 = Manager("002", "Петр Петров", "IT отдел")
    technician1 = Technician("003", "Сергей Сергеев", "Сети")
    tech_manager1 = TechManager("004", "Анна Сидорова", "Разработка", "Базы данных")
    
    print(f"✓ Создан Employee: {emp1.get_info()}")
    print(f"✓ Создан Manager: {manager1.get_info()}")
    print(f"✓ Создан Technician: {technician1.get_info()}")
    print(f"✓ Создан TechManager: {tech_manager1.get_info()}")
    
    # 2. Тестируем методы каждого класса
    print("\n2. ТЕСТИРУЕМ МЕТОДЫ КАЖДОГО КЛАССА:")
    print(f"Manager метод: {manager1.manage_project()}")
    print(f"Technician метод: {technician1.perform_maintenance()}")
    print(f"TechManager метод (от Manager): {tech_manager1.manage_project()}")
    print(f"TechManager метод (от Technician): {tech_manager1.perform_maintenance()}")
    
    # 3. Тестируем добавление сотрудников только в TechManager (у него есть team)
    print("\n3. ДОБАВЛЯЕМ СОТРУДНИКОВ В TECHMANAGER:")
    print(tech_manager1.add_employee(emp1))
    print(tech_manager1.add_employee(manager1))
    print(tech_manager1.add_employee(technician1))
    
    # 4. Создаем сложную иерархию только с TechManager (у них есть recursive_team_info)
    print("\n4. СОЗДАЕМ СЛОЖНУЮ ИЕРАРХИЮ С TECHMANAGER:")
    
    # Создаем второго TechManager и добавляем его в команду первого
    tech_manager2 = TechManager("005", "Ольга Новикова", "QA", "Тестирование")
    tech_manager1.add_employee(tech_manager2)
    
    # Добавляем сотрудников во второго TechManager
    emp2 = Employee("006", "Мария Васильева")
    emp3 = Employee("007", "Дмитрий Козлов")
    tech_manager2.add_employee(emp2)
    tech_manager2.add_employee(emp3)
    
    # Создаем третьего TechManager и добавляем его во второго
    tech_manager3 = TechManager("008", "Алексей Морозов", "Автотесты", "Python")
    tech_manager2.add_employee(tech_manager3)
    
    emp4 = Employee("009", "Екатерина Ветрова")
    tech_manager3.add_employee(emp4)
    
    print("✓ Создана сложная иерархия с TechManager")
    
    # 5. Тестируем обычный просмотр команды
    print("\n5. ОБЫЧНЫЙ ПРОСМОТР КОМАНДЫ TECHMANAGER:")
    print(tech_manager1.get_team_info())
    
    # 6. Тестируем рекурсивный просмотр
    print("\n6. РЕКУРСИВНЫЙ ПРОСМОТР ВСЕЙ ИЕРАРХИИ:")
    print(tech_manager1.recursive_team_info())
    
    # 7. Тестируем что обычные Manager и Technician работают корректно
    print("\n7. ТЕСТИРУЕМ ОБЫЧНЫХ СОТРУДНИКОВ:")
    print(f"Manager: {manager1.get_info()} - {manager1.manage_project()}")
    print(f"Technician: {technician1.get_info()} - {technician1.perform_maintenance()}")
    
    # 8. Показываем разницу между классами
    print("\n8. СРАВНЕНИЕ ВОЗМОЖНОСТЕЙ КЛАССОВ:")
    print(f"Employee имеет команду: {hasattr(emp1, 'team')}")
    print(f"Manager имеет команду: {hasattr(manager1, 'team')}")
    print(f"Technician имеет команду: {hasattr(technician1, 'team')}")
    print(f"TechManager имеет команду: {hasattr(tech_manager1, 'team')}")
    print(f"TechManager имеет recursive_team_info: {hasattr(tech_manager1, 'recursive_team_info')}")
    
    print("\n=== ТЕСТИРОВАНИЕ ЗАВЕРШЕНО УСПЕШНО ===")

