import math as m
import datetime as d
import my_module as mm
import os
#print(m.sqrt(10))

#print(f"Текущая дата и время: {d.datetime.now()}")

#print(mm.f(5,10))



def create_simple_package(package_name="my_package"):
    """
    Создает пакет c указанным именем
    package_name - название папки пакета
    """
    # Создаем папку для пакета
    os.makedirs(package_name, exist_ok=True)
    
    # Создаем основной файл пакета
    with open(f"{package_name}/__init__.py", "w", encoding='utf-8') as f:
        f.write(f'''
# Пакет {package_name}

def hello():
    return "Привет из пакета {package_name}!"

def read_file(filename):
    """Читает файл из папки пакета"""
    try:
        with open(f"{package_name}/{{filename}}", "r", encoding='utf-8') as file:
            return file.read()
    except:
        return "Файл не найден"

def write_file(filename, text):
    """Записывает текст в файл"""
    with open(f"{package_name}/{{filename}}", "w", encoding='utf-8') as file:
        file.write(text)
    return "Файл записан"

def get_package_name():
    """Возвращает название пакета"""
    return "{package_name}"
''')

    # Создаем несколько текстовых файлов в папке
    files = [f'file{n}.py' for n in range(0,int(input('сколько файло .py нужно создать ')))]
    
    for file in files:
        with open(f"{package_name}/{file}", "w", encoding='utf-8') as f:
            f.write("")  # Создаем пустые файлы

    print(f"Пакет '{package_name}' создан!")

#create_simple_package("pac") 

# Проверяем работу пакетов
#print("\n=== Тестирование my_package ===")
import pac as my_package 

#print(my_package.hello())
#print(my_package.get_package_name())
#my_package.write_file("test.txt", "Текст для my_package")
#print(my_package.read_file("test.txt"))




from pac import file0 

#print(file0.chisl('1223+12-122232'))

from pac import file1 as pf1

#print(pf1.t('122'))

from pac import file2 as pf2

#print(pf2.maxermod(-5,2))
