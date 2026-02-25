class Test:
	def __init__(self,msg):
		self.msg=msg
		print("constructor",self.msg)
	def __del__(self):
		print("destructor",self.msg)
t=Test("first")
t1=Test("second")
del t
t2=Test("third")

