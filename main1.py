class fruit:
    
    def __init__(self, name, color):
        self.name = name
        self.color = color

    def intro(self):
        print("Hello, I am", self.name)

mango = fruit("Mango", "Green")

mango.intro()

