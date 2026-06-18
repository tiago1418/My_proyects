import random
import string

# Pedir longitud de la contraseña
length = int(input("How many characters do you want in your password? "))

# Caracteres disponibles
characters = string.digits # string.ascii_letters + string.punctuation

# Generar contraseña
password = ""
for i in range(length):
    password += random.choice(characters)

# Mostrar resultado
print("Your password is:", password)
