#!/usr/bin/env python3
# ########################################################################### #
#   shebang: 1                                                                #
#                                                          :::      ::::::::  #
#   ft_plant_growth.py                                   :+:      :+:    :+:  #
#                                                      +:+ +:+         +:+    #
#   By: belaindr <belaindr@student.42antananarivo.   +#+  +:+       +#+       #
#                                                  +#+#+#+#+#+   +#+          #
#   Created: 2026/04/15 14:59:21 by belaindr            #+#    #+#            #
#   Updated: 2026/05/27 08:32:52 by belaindr           ###   ########.fr      #
#                                                                             #
# ########################################################################### #

class Plant:
    def __init__(self, name: str, height: float, age: int) -> None:
        self.name = name
        self.height = height
        self.age_value = age

    def grow(self) -> None:
        self.height += 0.8

    def age(self) -> None:
        self.age_value += 1

    def show(self) -> None:
        print(f"{self.name.capitalize()}: {self.height:.1f}cm, "
              f"{self.age_value} days old")


if __name__ == "__main__":
    rose = Plant("rose", 25.0, 30)
    initial_height: float = rose.height
    print("=== Garden Plant Growth ===")
    rose.show()
    for i in range(1, 8):
        print(f"=== Day {i} ===")
        rose.grow()
        rose.age()
        rose.show()
    total_growth: float = rose.height - initial_height
    print(f"Growth this week: {total_growth:.1f}cm")
