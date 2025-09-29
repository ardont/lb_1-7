class Employee:
    def __init__(self,id, name ):
        self.name=name
        self.id=id

    def get_info(self):
        return f'id:  {self.id}  имя:  {self.name} '

class Manager(Employee):
    def __init__(self, department, id, name):
        
        super().__init__(id, name)
        self.department=department

    def manage_project(self): 
        print(self.id)
        return f'отдел:  {self.department} '

class Technician(Employee):
     def __init__(self, specialization, id, name):
        
        super().__init__(id, name)
        self.specialization=specialization

     def perform_maintenance(self):
         print(self.id)
         return f'специализация:  {self.specialization}'
        
class TechManager(Employee, Manager, Technician):
    def __init__(self, id, name, department, specialization):
        super().__init__(id, name, department, specialization)

    def add_employee(): 
        pass
    def get_team_info():
        pass


        




