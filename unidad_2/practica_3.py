def crear_perfil(nc, **datos):
    return {"Numero de control": nc,**datos}
perfil = crear_perfil("27875054",alumno="Francisco Ramirez Cruz",Semestre="2",Carrera="Programacion")
print(perfil["Numero de control"],perfil["alumno"],perfil["Semestre"],perfil["Carrera"])
perfil2 = crear_perfil("27875024",alumno="Maximiliano Primero Soledad",Semestre="3",Carrera="Ventas")
print(perfil2["Numero de control"],perfil2["alumno"],perfil2["Semestre"],perfil2["Carrera"])
