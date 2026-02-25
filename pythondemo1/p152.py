class student:
    def __init__(self):
        self.name = ""

    def setName(self, name):
        self.name = name

    def getName(self):
        return self.name


s1 = student()
s1.setName("rahul")
print("student name:", s1.getName())