name = "OMKar"

print(len(name))  # Output: 5
print(name.endswith("ar"))  # Output: True
print(name.startswith("OM"))  # Output: True
print(name.count("O"))  # Output: 1
print(name.capitalize())  # Output: "Omkar" # Capitalizes the first letter
print(name.find("m"))  # Output: 1 # Returns the index of first occurrence      
print(name.replace("O", "A"))  # Output: "AMKar" # Replaces O with A
print(name*3)  # Output: "OMKarOMKarOMKar" # Repeats the string 3 times
print(name[1:4])  # Output: "MK" # Slices the string    
print(name.lower())  # Output: "omkar" # Converts to lowercase
print(name.upper())  # Output: "OMKAR" # Converts to uppercase  


# replace string in RAPL
# a = "my name is karan"
# a.replace("karan" , "karuna")  # Output: "my name is karuna"