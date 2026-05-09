empty_list = []
print(empty_list)

numbers = [1, 2, 3, 4, 5]
print(numbers)

num=int(input("Enter the number of elements you want to add: "))
list1=[]
for i in range(num):
    element=int(input("Enter the element: "))
    list1.append(element)
print("The list you entered is: ", list1)

list1=list1*3
print("The list after multiplying by 3 is: ", list1)

list2=[1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
reverse_list=list2[::-1]
print("The original list is: ", list2)
print("The reversed list is: ", reverse_list)
