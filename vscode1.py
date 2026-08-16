#ข้อ1
def square(a):
    return a ** 2

print(square(5))  

#ข้อ2
def sum_of_squares(ls):
    return sum(x ** 2 for x in ls)

print(sum_of_squares([1, 2, 3]))  

#ข้อ3
def concat_strings(str1, str2, str3):
    return str1 + str2 + str3

print(concat_strings("Hello", " ", "World")) 

#ข้อ4
def calculate_discount(price, discount):
    return price - (price * (discount / 100))

print(calculate_discount(1000, 15))  

#ข้อ5
def find_index(ls, k):
    if k in ls:
        return ls.index(k)
    return -1  
data = [10, 20, 30, 40, 50]
print(find_index(data, 30)) 

#ข้อ6
def get_month_name(month_num):
    months = [
        "January", "February", "March", "April", "May", "June",
        "July", "August", "September", "October", "November", "December"
    ]
    if 1 <= month_num <= 12:
        return months[month_num - 1]
    return "Invalid month"

print(get_month_name(5))  

#ข้อ7
def find_minimum(ls):
    return min(ls)

numbers = [45, 12, 89, 3, 27]
print(find_minimum(numbers))  