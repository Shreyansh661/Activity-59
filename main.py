class parrot:
    species = "Maccaw"

    def __init__(self,name,age):
        self.name = name
        self.age = age
parrot1 = parrot("Mike",2)
parrot2 = parrot("Afton",1)
print("the species of the parrots are",parrot.species,"\n")
print("The name and age of the first parrot is ",parrot1.name,parrot1.age)
print()
print("The name and age of the second parrot is ",parrot2.name,parrot2.age)
