no1=int(input("enter first no"))
no2=int(input("enter second no"))
print("\nEnter an operator(+, -, *, //):")
op=input("enter an operator")
if op=="+":
	print("result=",no1+no2)
elif op=="-":
	print("result=",no1-no2)
elif op=="*":
	print("result=",no1*no2)
elif op=="//":
	print("result=",no1//no2)

else:
	print("invalid operator")


