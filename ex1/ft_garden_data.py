class Plant:
    def __init__(self, name, height, age):
        self.name = name
        self.height = height
        self.age = age


def ft_garden_data():
    nplant = input("Name of plant: ")
    hplant = input("Height of plant: ")
    aplant = input("Age of plant: ")
    naplant = input("Name of plant 2: ")
    heplant = input("Height of plant 2: ")
    agplant = input("Age of plant 2: ")
    namplant = input("Name of plant 3: ")
    heiplant = input("Height of plant 3: ")
    ageplant = input("Age of plant 3: ")
    plant1 = Plant(nplant, hplant, aplant)
    plant2 = Plant(naplant, heplant, agplant)
    plant3 = Plant(namplant, heiplant, ageplant)
    print("----- Plant of Garden -----")
    print(plant1.name + ":", plant1.height + "cm,", plant1.age + " days old")
    print(plant2.name + ":", plant2.height + "cm,", plant2.age + " days old")
    print(plant3.name + ":", plant3.height + "cm,", plant3.age + " days old")


ft_garden_data()
