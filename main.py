class food:
    grade = "A++++"
    type = "spicy"

    def __init__(self, name, rating):
        self.name = name
        self.rating = rating

Chocolate = food("Chocolate", "5/10😃")
Kimchijjigae = food("Kimchi-jjigae", "8/10😘")
Hibachi = food("Hibachi", "10/10💖")

print("I like",Chocolate.name,"but is too sweet so I give it a",Chocolate.rating,". I prefer",Chocolate.type,"it doesnt get an",Chocolate.grade)
print("I like",Kimchijjigae.name,"but it is not spicy enough so I give it a",Kimchijjigae.rating,". I prefer",Kimchijjigae.type," foods that are spicier it doesnt get an",Kimchijjigae.grade)
print("I love",Hibachi.name,"it is perfect, i give it a",Hibachi.rating,". it is",Hibachi.type,"enough it gets an",Hibachi.grade)