def crf(fil, text='новый файл,'):
    with open(fil, 'w', encoding='utf-8') as file:
        file.write(text)
    print(f"Файл создан: {fil}")
    print(f"Записан текст: {text}")
# Чтение всего файла 
def f1(s):
    try:
        with open(s, 'r', encoding='utf-8') as file: 
            content = file.read()
            print(content)
    except FileNotFoundError:
         
         print('файла с таким названием нет')
         ch=0
    
         ch=str(input('создать новый файл с таким же именем? (1.да)_(2.c другим именем)_(3.(любой символ).не создавать)'))
         if ch=='1':
            crf(s)
         elif ch=='2':
            crf(input(str('вставь адрес вместе с " "  ')))
         else:
            print('нет,  так нет,  кто спорит то ')
        
        
# Построчное чтение 
def f2(s):
    try:
        with open(s, 'r', encoding='utf-8') as file: 
            for line in file:
                print(line)
    except FileNotFoundError:
         
         print('файла с таким названием нет')
         ch=0
    
         ch=str(input('создать новый файл с таким же именем? (1.да)_(2.c другим именем)_(3.(любой символ).не создавать)'))
         if ch=='1':
            crf(s)
         elif ch=='2':
            crf(input(str('вставь адрес вместе с " "  ')))
         else:
            print('нет,  так нет,  кто спорит то ')
        
        
        

def readex(n, s=r'C:\Users\Сергей\Desktop\lb1-7\example.txt'): 
    if n == 1:
        f1(s)
    elif n == 2:
        f2(s)

#readex(int(input('как будем читать текст (1)разом или (2)построчно?  ')))

def f(fil, text, n=1):
    with open(fil, 'a', encoding='utf-8') as fil:
        fil.write(text + '\n')
    readex(n, r'user_input.txt' )  
    

#f('user_input.txt', input('что запишем?  '))


#f2('11.txt')
#f1('11.txt')