#!/usr/bin/env python3
# ########################################################################### #
#   shebang: 1                                                                #
#                                                          :::      ::::::::  #
#   ft_garden_security.py                                :+:      :+:    :+:  #
#                                                      +:+ +:+         +:+    #
#   By: belaindr <belaindr@student.42antananarivo.   +#+  +:+       +#+       #
#                                                  +#+#+#+#+#+   +#+          #
#   Created: 2026/04/20 14:14:52 by belaindr            #+#    #+#            #
#   Updated: 2026/06/02 14:56:37 by belaindr           ###   ########.fr      #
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
        if (height < 0):
            print(f"{self.name}: Error, height can't be negative")
            print("Height update rejected")
            return (0.0)
        else:
            self._height = height
            return (self._height)

    def set_age(self, age: int) -> int:
        if (age < 0):
            print(f"{self.name}: Error, age can't be negative")
            print("Age update rejected")
            return (0)
        else:
            self._age = age
            return (self._age)

    def get_age(self) -> int:
        return (self._age)

    def get_height(self) -> float:
        return (self._height)

    def show(self) -> None:
        print(f"{self.name}: {self.get_height():.1f}cm,"
              f" {self.get_age()} days old")


if __name__ == "__main__":
    print("=== Garden Security System ===")
    plant1 = Plant("Rose", 4, 10)
    print("Plant created: ", end="")
    plant1.show()
    print("")
    plant1.set_height(25)
    print(f"Height updated: {plant1.get_height():.1f}cm")
    plant1.set_age(30)
    print(f"Age updated: {plant1.get_age()} days")
    plant1.get_height()
    print("")
    plant1.set_height(-1)
    plant1.set_age(-2)
    height = plant1.get_height()
    age = plant1.get_age()
    print("")
    print("Current state: ", end="")
    plant1.show()
