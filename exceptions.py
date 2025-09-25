# # Handling zero Division KeyError
# try:
#     x = 10/0
# except:
#     print("X cannot divide by zero")
# finally:
#     print("programme ended")


# Multiple exceptions
try:
    num=int("abc")
    result=10/0
except:
    print("X invalid number")
    print("X cannot divide by zero")
finally:
    print("done")

# catch any exception
try:
    f = open("data.txt")
except Exception as e:
    print("error:",e)
finally:
    print("file handling attempted")