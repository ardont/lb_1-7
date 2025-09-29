def greet(name): 
    print(f'привет, {name}')
    
# greet(input(str('как тебя зовут? ')))

def square(number):
    return(number**2)
#print(square(int(input('введи число  '))))

def max_of_two(Z): 
    x,y=Z
    return(max(x,y))
#print(max_of_two(list(map(int, input('два числа через пробел ').split()))))

def describe_person(name, age=30):
    print(f'I aaam {name} and i have {age} лет старости')
#describe_person('joooonsina', )

def is_prime(number): 
    

    if number>1 and int(number)==number:
        for i in range(2,int((number**0.5))+1):
            if number%i==0:
                return False
        return True
    
    return False
print(is_prime())
print(is_prime(12))
print(is_prime(-12))
print(is_prime(12.03))
print(is_prime(13.000000000))
