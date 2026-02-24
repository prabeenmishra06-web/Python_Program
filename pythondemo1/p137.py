class Employe(object):
	def __init__(self,id,name,sal):
		self.Id=id
		self.Name=name
		self.sal=sal
	def show():
		print("Employe Id=",self.id)
		print("Employe name=",self.name)
		print("salary of Employe=",self.sal)
#a=employe()
print("enter Employe Id")
Id=int(input())
print("enter Employe name")
name=str(input())
print("enter salary of Employe")
sal=float(input())
d=Employe(Id,name,sal)