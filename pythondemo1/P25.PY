print("enter basic salary")
salary=float(input())
if salary>=5000:
	da=salary*0.3
	hra=salary*0.2

else:
	da=salary*0.2
	hra=salary*0.4
total_salary=salary+da+hra
print("total total_salary",total_salary)
print("basic salary=",salary)
print("da=",da)
print("hra=",hra)

