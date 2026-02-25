class Test:
	def __init__(self):
		print("constructor")
	def __init__(self):
		print("destructor")
t=Test()
t1=Test()
del t 
t2=Test()



#constructor/destructor
class test:
	def __init__(self):
		print("constructor")
	def __del__(self):
		print("destructor")
t=test()
t1=test()
del t
t2=test()