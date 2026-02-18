#!/usr/bin/env python3
# ########################################################################### #
#                                                                             #
#                                                          :::      ::::::::  #
#   ft_plant_types.py                                    :+:      :+:    :+:  #
#                                                      +:+ +:+         +:+    #
#   By: khebert <khebert@student.42perpignan.fr>     +#+  +:+       +#+       #
#                                                  +#+#+#+#+#+   +#+          #
#   Created: 2026/02/18 22:34:31 by khebert             #+#    #+#            #
#   Updated: 2026/02/19 00:24:07 by khebert            ###   ########.fr      #
#                                                                             #
# ########################################################################### #

class Plant:
    def __init__(self, name, height, ages):
        self.name = name
        self.set_height(height)
        self.set_age(ages)

    def set_height(self, value):
        if value < 0:
            print("Security : Negative height rejected")
            return 1
        else:
            self._height = value
            return 0

    def set_age(self, value):
        if value < 0:
            print("Security : Negative age rejected")
            return 1
        else:
            self._ages = value
            return 0

    def get_age(self):
        return self._ages

    def get_height(self):
        return self._height

    def grow(self):
        self._height += 3

    def age(self):
        self._ages += 1

    def get_info(self):
        return f"Created: {self.name} ({self._height}cm, {self._ages} days)"


class Flower(Plant):
    def __init__(self, name, height, ages, color):
        super().__init__(name, height, ages)
        self.color = color

    def bloom(self):
        print(f"{self.name} is blooming beautifully\n")

    def get_info(self):
        return f"{super().get_info()}, {self.color} color"


class Tree(Plant):
    def __init__(self, name, height, ages, diameter):
        super().__init__(name, height, ages)
        self.diameter = diameter

    def produce_shade(self):
        print(f"{self.name} provides {self._height * self.diameter} squares\n")

    def get_info(self):
        return f"{super().get_info()}, {self.diameter}cm diameter"


class Vegetable(Plant):
    def __init__(self, name, height, ages, harvest_season, nutri):
        super().__init__(name, height, ages)
        self._harvest_season = harvest_season
        self._nutri = nutri

    def get_info(self):
        return f"{super().get_info()}, {self._harvest_season} harvest"


def ft_plant_types():
    flower_list = [
        Flower("Rose", 25, 2, "Pink"),
        Flower("Rose2", 52, 3, "Red")
    ]
    tree_list = [
        Tree("Arbre", 1234, 12, 50),
        Tree("Arbre2", 4321, 21, 5)
    ]
    vegetable_list = [
        Vegetable("Truc", 21, 23, "summer", "A"),
        Vegetable("Truc2", 12, 32, "autumn", "C")
    ]

    print("--- Garden plant ---\n")
    for i in range(1):
        plant = flower_list[i]
        print(plant.get_info())
        plant.bloom()

    for i in range(1):
        tree = tree_list[i]
        print(tree.get_info())
        tree.produce_shade()

    for i in range(1):
        vegetable = vegetable_list[i]
        print(vegetable.get_info())
        print(f"{vegetable.name} is rich in vitamin {vegetable._nutri}")


if __name__ == "__main__":
    ft_plant_types()
