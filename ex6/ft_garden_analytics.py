#!/usr/bin/env python3
# ########################################################################### #
#   shebang: 1                                                                #
#                                                          :::      ::::::::  #
#   ft_garden_analytics.py                               :+:      :+:    :+:  #
#                                                      +:+ +:+         +:+    #
#   By: belaindr <belaindr@student.42antananarivo.   +#+  +:+       +#+       #
#                                                  +#+#+#+#+#+   +#+          #
#   Created: 2026/05/27 09:58:28 by belaindr            #+#    #+#            #
#   Updated: 2026/06/02 15:05:44 by belaindr           ###   ########.fr      #
#                                                                             #
# ########################################################################### #

class Plant:
    def __init__(self, name: str, height: float, age: int) -> None:
        self.name = name
        self._age = self.set_age(age)
        self._height = self.set_height(height)
        self.stats = self.Stats()

    class Stats:
        def __init__(self) -> None:
            self.nb_show = 0
            self.nb_age = 0
            self.nb_grow = 0

        def display(self) -> None:
            print(f"Stats: {self.nb_grow} grow, {self.nb_age}"
                  f" age, {self.nb_show} show")

    @staticmethod
    def is_old(age: int) -> bool:
        return (age > 365)

    @classmethod
    def create_anonymous(cls) -> "Plant":
        return cls(name="Unknown plant", age=0, height=0.0)

    def age(self) -> None:
        self._age += 1
        self.stats.nb_age += 1

    def grow(self, value: float = 0.8) -> None:
        self._height += value
        self.stats.nb_grow += 1

    def set_height(self, height: float) -> float:
        if height < 0:
            print(f"{self.name}: Error, height can't be negative")
            print("Height update rejected")
            return (0.0)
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
        self.stats.nb_show += 1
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
        self.tree_stats = self.Tree_stat()

    class Tree_stat(Plant.Stats):
        def __init__(self) -> None:
            super().__init__()
            self.nb_shade = 0

        def display(self) -> None:
            super().display()
            print(f"{self.nb_shade} shade")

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

    def grow(self, value: float = 2.1) -> None:
        self._height += value

    def show(self) -> None:
        super().show()
        print(f" Harvest season: {self.harvest_season}")
        print(f" Nutritional value: {self.nutritional_value}")


class Seed(Flower):
    def __init__(self, name: str, height: float, age: int, color: str) -> None:
        super().__init__(name, height, age, color)
        self.seed = 0

    def bloom(self) -> None:
        super().bloom()
        self.seed = 42
        print(f"Seeds: {self.seed}")


def statistics(plant: Plant) -> None:
    print(f"[statistics for {plant.name}]")
    plant.stats.display()


if __name__ == "__main__":
    print("=== Garden statistics ===")
    print("=== Check year-old")
    print(f"Is 30 days more than a year? -> {Plant.is_old(30)}")
    print(f"Is 400 days more than a year? -> {Plant.is_old(400)}")
    print()
    print()

    print("=== Flower")
    rose = Flower("Rose", 15.0, 10, "red")
    statistics(rose)
    print("[asking the rose to grow and bloom]")
    rose.grow(8)
    rose.bloom()
    statistics(rose)
    print()

    print("=== Tree")
    oak = Tree("Oak", 200.0, 365, 5.0)
    statistics(oak)
    print("[asking the oak to produce shade]")
    oak.produce_shade()
    statistics(oak)
    print()

    print("=== Seed")
    sunflower = Seed("Sunflower", 80.0, 45, "yellow")
    print("[make sunflower grow, age and bloom]")
    sunflower.set_age(64)
    sunflower.grow(30)
    sunflower.age()
    sunflower.bloom()
    statistics(sunflower)
    print()

    print("=== Anonymous")
    unknown = Plant.create_anonymous()
    unknown.show()
    statistics(unknown)
