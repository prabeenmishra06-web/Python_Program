def display(*args,**kwargs):
	print("positional arguments:", args)
	print("keyword arguments:",kwargs)
display(1,2,3, name="alice",age=30)