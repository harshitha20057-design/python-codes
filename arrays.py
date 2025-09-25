# # integer array
# import array
# numbers = array.array('i',[1,2,3,4,5])
# print(numbers)


# # float array
# import array
# floats =  array.array('f',[1.1,2.2,3.3])
# print(floats)


# # accessing elements
# import array
# nums = array.array('i',[10,20,30,40])
# print(nums[0])
# print(nums[2])
# print(nums[-1])


# slicing arrays
# import array
# nums = array.array('i',[10,20,30,40,50])
# print(nums[1:4])
# print(nums[0:])
# print(nums[::-1])
# print(nums[1:])
# print(nums[-2:])


# # adding elements
# import array
# nums = array.array('i',[1,2,3])
# nums.append(4)
# print(nums)


# # insert
# import array
# nums = array.array('i',[1,2,3,4])
# nums.insert(1,10)
# print(nums)


# # removing elements
# import array
# nums = array.array('i',[1,10,2,3,4])
# nums.remove(10)
# print(nums)


import array
nums = array.array('i',[1,2,3,4])
del nums[0]
print(nums)         