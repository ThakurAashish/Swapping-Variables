# x = int(input("Enter a value for x :"))
# y = int(input("Enter a value for y :"))

# temp = x
# x = y 
# y = temp

# print("The value of x after swapping is : {}".format(x))
# print("The value of y after swapping is : {}".format(y))


# BY COMMA OPERATOR

x = int(input("Enter a value for x :"))
y = int(input("Enter a value for y :"))

x,y = y,x

print("The value of x after swapping is : {}".format(x))
print("The value of y after swapping is : {}".format(y))