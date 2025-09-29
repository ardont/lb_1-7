
n=int(input('Введите число: '))
for i in range(1,n+1):
    print(i)



def f(a,b):
    if a>b: return a
    return b
n1=int(input('Введите первое число: '))
n2=int(input('Введите второе число: '))

print('Большее число: ', f(n1,n2))