# # create an array of integers and print the first element and the last element using indexing
# import array
# nums = array.array('i',[2,5,6,7,8])
# print(nums[0])
# print(nums[-1])


# # print the elements from index 2 to 5
# import array
# nums = array.array('i',[2,5,6,7,8,9])
# print(nums[2:5])


# # slice with negative indices
# import array
# nums = array.array('i',[1,3,5,7,9])
# print(nums[-1:])
# print(nums[-2:])
# print(nums[:-2])
# print(nums[-5:-2])


# # print every second element of the array stsrting from the beginning
# import array
# nums = array.array('i',[1,3,5,7,9])
# print(nums[::2])


# # question 5
# import array
# nums = array.array('i',[1,3,5,7,9])
# print(nums[::-1])


# # question 6
# import array
# nums = array.array('i',[5,10,15,20,25,30])
# print(nums[:4])
# # calculate sum using a loop
# slice_arr = nums[:4]
# sum = 0
# for num in slice_arr:
#     sum += num
# print(sum)


# # basic operations
# import array
# nums = array.array('i',[10,20,30,40,50])
# print(len(nums))

# import array
# nums = array.array('i',[10,20,30,40,50])
# print(sum(nums))

# import array
# nums = array.array('i',[10,20,30,40,50])
# print(max(nums))

# import array
# nums = array.array('i',[10,20,30,40,50])
# print(min(nums))


# # question of functions
# def multi(a,b):
#     print("multi is:,",a*b)
# multi(5,4)


# # question
# num = int(input("Enter number:"))
# def func():
#     if num%2==0:
#         print("even number")
#     else:
#         print("odd number")
# func()


# # question 3
# num1 = int(input("Enter num1:"))
# num2 = int(input("Enter num2:"))
# num3 = int(input("Enter num3:"))
# numbers = num1,num2,num3
# def func():
#     print(max(numbers))
# func()


# # question 4
# name = str(input("Enter name:"))
# def func():
#     print(name[::-1])
# func()
    

# # question 5
# num = int(input("Enter number:"))
# factorial = 1
# for i in range(1,num+1):
#     factorial*=i
# def func():
#     print(factorial)
# func()


# question 6
# name = str(input("Enter name:"))
# vowels = "aeiouAEIOU"
# def vowel():
#     count = 0
#     for char in name:
#      if char in vowels:
#         count +=1
#     return count
# print(vowel())


# question 1
# num1 = int(input("Enter num1:"))
# num2 = int(input("Enter num2:"))
# print("num1+num2:",num1+num2)
# print("num1-num2:",num1-num2)
# print("num1*num2:",num1*num2)
# print("num1/num2:",num1/num2)
# print("num1//num2:",num1//num2)
# print("num1%num2:",num1%num2)

# question 2
# import array
# nums = array.array('i',[1,3,5,7,9,1])
# print(sum(nums))
# average = sum(nums)/2
# print(average)

# # question 3
# num1 = int(input("Enter number:"))
# num2 = int(input("Enter number:"))
# if num1==num2:
#     print("equal")
# else:
#     print("not equal")


# # questions
# import array
# nums = array.array('i',[2,4,6,8,0,1,3,5,7])
# print(sum(nums))
# average = sum(nums)/2
# print(average)


# # question
# f = open("student.txt","w")
# f.write("Harshitha\n")
# f.close()


# #question
# num = [1,2,3,4,5]
# def func():
#     print(sum(num))
# func()


# # question
# marks = int(input("Enter marks:"))
# if marks>=90:
#     print("Grade A")
# elif marks>=80:
#     print("Grade B")
# elif marks>=30:
#     print("pass")
# else:
#     print("fail")


# question
f = open("student.txt","w")
f.writelines(["Harshitha\n","Deekshitha\n","Rajitha\n","Pandu\n","Puppy\n"])
f.close()
