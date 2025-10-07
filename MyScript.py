"""""
# task 1
day = 5 #int
temperature = 18.5 #float
is_student = True #bool
name = 'Alina' #string
products = ['berry', 'tomato', 'bread'] #list


print(day)
print(type(day))

print(temperature)
print(type(temperature))

print(is_student)
print(type(is_student))

print(name)
print(type(name))

print(products)
print(type(products))

# task 2
var_one=10
var_two=20

# This is
# an example of a multiline
# comment in Python.

word='Hello'
print(word)

# task 3
best_friend = 'Anne'
print('My best friend is '+ best_friend)

my_value = 15

age = 18
print(age == 10)

a, b = '10', '20'
print(a + b)

print('To comment a line of code you # at the beginning of the line.')

# task 4
a = 5
b = 2
print(a == b)
print(a >= b)
print(a * b)
print(a ** b)
print(a / b)
print(a // b)
print(a % b)
a += b
print(a)
a *= b
print(a)

# task 5
a = 16 / 2 + 6 / 2 ** 2
print(a)

a = 16 /(( 2 + 6 )/ 2) ** 2
print(a)

# task 6
# Calculate total IPv6 addresses (2^128)
total_ipv6_addresses = 2 ** 128
print(total_ipv6_addresses)
"""""

# New exercise
# Task 1
revenue = 45_897_513
profit = revenue * 0.127
print(f'The profit is ${profit:.1f}')

# Task 2
my_str = 'wlo1 Link encap:Ethernet HWaddr b4:6d:83:77:85:f3'
mac = my_str[len(my_str)-17:]
print(mac)

mac_second = my_str[32:]
print(mac_second)

mac_third = my_str.split()[-1]
print(mac_third)

mac_four = my_str[-1:-18:-1]
mac_four = mac[::-1]     # reverse the string
print(mac_four)

# Task 3
text = 'It displayed: "You\'ve got an error!"'
print(text)

# Task 4 - convert feet (ft) to centimeters (cm)
#ft = float(input('Enter distance in ft: '))
#cm = ft * 30.48
#print(f'{ft} ft = {cm:.2f} cm')

# Task 5 - if a string is a palindrome
s1 = 'mom'
print(f'Is s1 palindrome? => {s1 == s1[::-1]}')
s2 = 'eve'
print(f'Is s2 palindrome? => {s2 == s2[::-1]}')
s3 = 'Daddy'
print(f'Is s3 palindrome? => {s3 == s3[::-1]}')

# Task 6
#my_str = input('Enter a string(min 2 chars):')
#new_str = my_str[:2] + my_str[-2:]
#print(new_str)

# Task 7
#my_str = input('Enter a string:')
#char = my_str[0]
#new_str = my_str[1:].replace(char, '$')
#new_str = char + new_str
#print(new_str)

# Task 8
n = 12384756982
n_comma = f'{n:,}'

print(n_comma)

print(n_comma.replace(',', '.'))



