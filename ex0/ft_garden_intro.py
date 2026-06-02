#!/usr/bin/env python3
# ########################################################################### #
#   shebang: 1                                                                #
#                                                          :::      ::::::::  #
#   ft_garden_intro.py                                   :+:      :+:    :+:  #
#                                                      +:+ +:+         +:+    #
#   By: belaindr <belaindr@student.42antananarivo.   +#+  +:+       +#+       #
#                                                  +#+#+#+#+#+   +#+          #
#   Created: 2026/04/13 15:01:19 by belaindr            #+#    #+#            #
#   Updated: 2026/06/02 14:47:59 by belaindr           ###   ########.fr      #
#                                                                             #
# ########################################################################### #

def welcome() -> None:
    print("=== Welcome to My Garden ===")
    name: str = "Rose"
    height: int = 25
    age: int = 30
    print(f"Plant: {name}")
    print(f"Height: {height}cm")
    print(f"Age: {age} days")
    print()
    print("=== End of Program ===")


if __name__ == "__main__":
    welcome()
