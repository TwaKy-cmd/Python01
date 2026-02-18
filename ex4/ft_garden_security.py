#!/usr/bin/env python3
# ########################################################################### #
#                                                                             #
#                                                          :::      ::::::::  #
#   ft_garden_security.py                                :+:      :+:    :+:  #
#                                                      +:+ +:+         +:+    #
#   By: khebert <khebert@student.42perpignan.fr>     +#+  +:+       +#+       #
#                                                  +#+#+#+#+#+   +#+          #
#   Created: 2026/02/18 21:14:03 by khebert             #+#    #+#            #
#   Updated: 2026/02/18 22:33:24 by khebert            ###   ########.fr      #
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


def ft_garden_security():
    dictonnary_plant = [{"name": "Rose", "height": 55, "ages": 12}]
    final_list = []

    for i in range(len(dictonnary_plant)):
        plant = Plant(dictonnary_plant[i]["name"],
                      dictonnary_plant[i]["height"],
                      dictonnary_plant[i]["ages"])
        final_list.append(plant)

    for plant in final_list:
        print(f"{plant.get_info()} \n")

    for plant in final_list:
        new_height = int(input("Enter new height : "))
        new_age = int(input("Enter new age : "))
        function_height = plant.set_height(new_height)
        function_age = plant.set_age(new_age)
        if function_height == 0:
            print(f"\nHeight updated : {new_height}cm [OK]")
        else:
            print(f"Invalid operation : height {new_height} [REJECTED]")

        if function_age == 0:
            print(f"Age updated : {new_age} days [OK]")
        else:
            print(f"Invalid operation : age {new_age} [REJECTED]")

    for plant in final_list:
        print(f"\nCurrent plant: {plant.get_info()}")


if __name__ == "__main__":
    ft_garden_security()
