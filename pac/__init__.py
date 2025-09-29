
# Пакет pac

def hello():
    return "Привет из пакета pac!"

def read_file(filename):
    """Читает файл из папки пакета"""
    try:
        with open(f"pac/{filename}", "r", encoding='utf-8') as file:
            return file.read()
    except:
        return "Файл не найден"

def write_file(filename, text):
    """Записывает текст в файл"""
    with open(f"pac/{filename}", "w", encoding='utf-8') as file:
        file.write(text)
    return "Файл записан"

def get_package_name():
    """Возвращает название пакета"""
    return "pac"
