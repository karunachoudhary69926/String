#  question : Write a letter template where you have to replace <|NAME|> with your name and <|DATE|> with today's date. 


letter = '''Dear <|NAME|>, 
You are selected!
 Date: <|DATE|>'''
print(letter.replace("<|NAME|>", "Omkar").replace("<|DATE|>", "20th June 2023"))
# .replace function ke chaning kar sakte ha isko channing bolte ha
