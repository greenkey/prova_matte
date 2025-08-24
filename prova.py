text = "Ciao"

final_text = text + " mondo"

name = input("Come ti chiami? ")

if name:
    final_text = text + " " + name
else:
    final_text = text + " mondo"
    
print(final_text) # Output: Ciao mondo  