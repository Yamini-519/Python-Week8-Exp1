a=int(input("enter first number:"))
b=int(input("enter second number:"))
print("list of tuples:",[(x,x*x) for x in range(a,b)])
