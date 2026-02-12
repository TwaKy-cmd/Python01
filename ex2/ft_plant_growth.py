# ########################################################################### #
#                                                                             #
#                                                          :::      ::::::::  #
#   ft_plant_growth.py                                   :+:      :+:    :+:  #
#                                                      +:+ +:+         +:+    #
#   By: khebert <khebert@student.42perpignan.fr>     +#+  +:+       +#+       #
#                                                  +#+#+#+#+#+   +#+          #
#   Created: 2026/02/12 21:14:17 by khebert             #+#    #+#            #
#   Updated: 2026/02/13 00:34:29 by khebert            ###   ########.fr      #
#                                                                             #
# ########################################################################### #

class Plant:
    def __init__(self, name, height, ages):
        self.name = name
        self.height = height
        self.ages = ages

    def grow(self):
        self.height += 3

    def age(self):
        self.ages += 1

    def get_info(self):
        return f"{self.name}: {self.height}cm, {self.ages} days old"


def ft_plant_growth():
    plants = []

    for i in range(3):
        name = input("Name of your plant : ")
        height = int(input("Height of your plant : "))
        ages = int(input("Age of your plant : "))
        plants.append(Plant(name, height, ages))

    initial_heights = {}
    for plant in plants:
        initial_heights[plant.name] = plant.height

    for day in range(1, 8):
        print(f"\n--- Day {day} ---\n")

        for plant in plants:
            print(plant.get_info())

            if day < 7:
                plant.grow()
                plant.age()

    for plant in plants:
        grow = plant.height - initial_heights[plant.name]
        print(f"\nGrowth this week ({plant.name}) : +{grow}cm")


if __name__ == "__main__":
    ft_plant_growth()
