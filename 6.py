class UserAccount:
    def __init__(self, username, email, password):
        self.username = username
        self.email = email
        self.password = password
    
    def get_info(self):
        print(self.username, self.email, self.password)
    def set_password(self, new_password): 
        print('новый пароль это хорошо, какая почта?')
        if  self.check_email( (input('ваш email:  '))):
            self.password = new_password
        else: 
            print('увы, но вы не вы')
    def check_password(self, password_user):  
        return self.password == password_user
    def check_email(self, email_user):  
        return self.email == email_user
#user1=UserAccount('jerry', 'собака.com', 'старый пароль')    
#user1.get_info()   
#user1.set_password('новый пароль')  
#print(user1.check_password('новый пароль'))  # Выведет: True
#print(user1.check_password('старый пароль'))  # Выведет: False
class Vehicle:
    def __init__(self, make, model):
        self.make = make
        self.model = model
    
    def get_info(self):
        return f"Марка: {self.make}, Модель: {self.model}"  

class Car(Vehicle):
    def __init__(self, make, model, fuel_type):
        super().__init__(make, model)
        self.fuel_type = fuel_type
    
    def get_info(self):
        base_info = super().get_info()  
        return f'{base_info}, Тип топлива: {self.fuel_type}'


#vehicle = Vehicle("Toyota", "Camry")
#car = Car("Tesla", "Model S", "Электричество")
    
#print("Vehicle:", vehicle.get_info()) 
#print("Car:", car.get_info())        
#print(0)   


print('120')



import transport_classes

print('021')

car = transport_classes.Car('BMW', 'X5', 'Бензин')
print('Инфо о машине:', car.get_info())

print('01209129')