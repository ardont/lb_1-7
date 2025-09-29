class Book:
    def __init__(self, title, author, year):
        self.title = title
        self.author = author
        self.year = year
    
    def get_info(self):
        return f'Название книги: {self.title}, Автор: {self.author}, Год издания: {self.year}'
    
book0= Book('в стране чудес', 'алиса', '15000 год правления витячей')
print(book0.get_info())

class Circle:
    def  __init__(self, r):
        self.r = r
        
    def get_radius(self):
        return f'ваш радиус {self.r}'
    def set_radius(self, new_radius):
        print('новый радиус')

        self.r = new_radius
 #       self.__init__(new_radius)

rsd=Circle('5')
print(rsd.get_radius()) 
rsd.set_radius(100500)
print(rsd.get_radius())     

