estudiantes = ["maria", "juan", "jose", "alison"]
print("Lista original:", estudiantes)
estudiantes.append("carla")
print("Lista completa:", estudiantes)
estudiantes.remove("alison")
for nombre in estudiantes:
    print("Estudiante:", nombre)