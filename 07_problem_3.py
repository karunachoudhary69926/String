# write a program detect double space in a string. 

name = "my name is karuna"
print(name.find("  "))  # Output: -1 (no double space found
name = "my  name is  karuna"
print(name.find("  "))  # Output: 2 (double space found at index 2