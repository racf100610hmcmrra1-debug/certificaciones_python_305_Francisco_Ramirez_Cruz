def crear_perfil(nombre,**datos):
    return{"Nombre":nombre, **datos}
perfil=crear_perfil("Ana",Ciudad="San felipe",Nivel="Basico")
print(perfil["Nombre"],perfil["Ciudad"],perfil["Nivel"])