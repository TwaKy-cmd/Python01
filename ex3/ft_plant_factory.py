#!/usr/bin/env python3
# ########################################################################### #
#                                                                             #
#                                                          :::      ::::::::  #
#   ft_plant_factory.py                                  :+:      :+:    :+:  #
#                                                      +:+ +:+         +:+    #
#   By: khebert <khebert@student.42perpignan.fr>     +#+  +:+       +#+       #
#                                                  +#+#+#+#+#+   +#+          #
#   Created: 2026/02/18 21:14:03 by khebert             #+#    #+#            #
#   Updated: 2026/02/18 22:03:20 by khebert            ###   ########.fr      #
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


def ft_plant_factory():
    dictonnary_plant = [{"name": "Rose", "height": 55, "ages": 12},
                        {"name": "Rose2", "height": 98, "ages": 13},
                        {"name": "Rose3", "height": 23, "ages": 14},
                        {"name": "Rose4", "height": 76, "ages": 15},
                        {"name": "Rose5", "height": 1150, "ages": 16},]
    final_list = []

    for i in range(5):
        plant = Plant(dictonnary_plant[i]["name"],
                      dictonnary_plant[i]["height"],
                      dictonnary_plant[i]["ages"])
        final_list.append(plant)

    for plant in final_list:
        print(plant.get_info())


if __name__ == "__main__":
    ft_plant_factory()
