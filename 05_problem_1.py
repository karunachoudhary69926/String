# question : Write a program to take your name as input from the user and greet them with "good afternoon, <name>!" using different string formatting methods.

name = input("Enter your name: ")
print("good afternoon, " + name + "!")  # Greets the user with their name
print(f"good afternoon, {name}!")  # Using f-string to greet the user with their name
print("good afternoon, {}".format(name))  # Using format method to greet the user with their name   
print("good afternoon, %s!" % name)  # Using % operator to greet the user with their name
