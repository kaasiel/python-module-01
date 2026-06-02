#!/usr/bin/env python3
# ########################################################################### #
#   shebang: 1                                                                #
#                                                          :::      ::::::::  #
#   ft_plant_types.py                                    :+:      :+:    :+:  #
#                                                      +:+ +:+         +:+    #
#   By: belaindr <belaindr@student.42antananarivo.   +#+  +:+       +#+       #
#                                                  +#+#+#+#+#+   +#+          #
#   Created: 2026/04/29 20:01:38 by belaindr            #+#    #+#            #
#   Updated: 2026/06/02 15:05:34 by belaindr           ###   ########.fr      #
#                                                                             #
# ########################################################################### #

class Plant:
    def __init__(self, name: str, height: float, age: int) -> None:
        self.name = name
        self._age = self.set_age(age)
        self._height = self.set_height(height)

    def age(self) -> None:
        self._age += 1

    def grow(self) -> None:
        self._height += 0.8

    def set_height(self, height: float) -> float:
        if height < 0:
            print(f"{self.name}: Error, height can't be negative")
            print("Height update rejected")
            return (0)
        else:
            self._height = height
            return (self._height)

    def set_age(self, age: int) -> int:
        if age < 0:
            print(f"{self.name}: Error, age can't be negative")
            print("Age update rejected")
            return (0)
        else:
            self._age = age
            return (self._age)

    def get_age(self) -> int:
        return self._age

    def get_height(self) -> float:
        return self._height

    def show(self) -> None:
        print(f"{self.name}: {self.get_height():.1f}cm, "
              f"{self.get_age()} days old")


class Flower(Plant):
    def __init__(self, name: str, height: float, age: int, color: str) -> None:
        super().__init__(name, height, age)
        self.color = color
        self.has_bloomed = False

    def show(self) -> None:
        super().show()
        print(f" Color: {self.color}")
        if not self.has_bloomed:
            print(f" {self.name} has not bloomed yet")

    def bloom(self) -> None:
        self.has_bloomed = True
        self.show()
        print(f" {self.name} is blooming beautifully!")


class Tree(Plant):
    def __init__(self, name: str, height: float, age: int,
                 trunk_diameter: float) -> None:
        super().__init__(name, height, age)
        self.trunk_diameter = trunk_diameter

    def show(self) -> None:
        super().show()
        print(f" Trunk diameter: {self.trunk_diameter:.1f}cm")

    def produce_shade(self) -> None:
        print(f"Tree {self.name} now produces a shade of "
              f"{self.get_height():.1f}cm long and "
              f"{self.trunk_diameter:.1f}cm wide.")


class Vegetable(Plant):
    def __init__(self, name: str, height: float, age: int,
                 harvest_season: str, nutritional_value: int = 0) -> None:
        super().__init__(name, height, age)
        self.harvest_season = harvest_season
        self.nutritional_value = nutritional_value

    def age(self) -> None:
        super().age()
        self.nutritional_value += 1

    def grow(self) -> None:
        self._height += 2.1

    def show(self) -> None:
        super().show()
        print(f" Harvest season: {self.harvest_season}")
        print(f" Nutritional value: {self.nutritional_value}")


if __name__ == "__main__":
    print("=== Garden Plant Types ===")

    print("=== Flower")
    plant1 = Flower("Rose", 15.0, 10, "red")
    plant1.show()
    print("[asking the rose to bloom]")
    plant1.bloom()
    print("")

    print("=== Tree")
    plant2 = Tree("Oak", 200.0, 365, 5.0)
    plant2.show()
    print("[asking the oak to produce shade]")
    plant2.produce_shade()
    print("")

    print("=== Vegetable")
    plant3 = Vegetable("Tomato", 5.0, 10, "April", 0)
    plant3.show()
    print(f"[make {plant3.name.lower()} grow and age for 20 days]")
    for _ in range(20):
        plant3.grow()
        plant3.age()
    plant3.show()
