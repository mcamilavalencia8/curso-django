#TAREA EXTRA:
titulo="Orgullo y prejuicio"
autor="Jane Austen"
anio=1813
precio=31.90
disponible=True
print(titulo, autor),
print(f"{titulo}, de {autor} ({anio})")
anio_texto=str(anio)
print("El año en texto es:", anio_texto)
#EJ 2: Buscar/preguntar autor
autor_buscado= input("¿Cuál es el autor? ")
print("El autor de este libro es", autor_buscado)
#EJ 3: Lista llamada libros con 4 dicc
#Listas
Libros=[
    {"titulo": "Nada", "autor": "Carmen Laforet"},
    {"titulo": "Emma", "autor": "Jane Austen"},
    {"titulo": "Rayuela", "autor": "Julio Cortazar"},
    {"titulo": "Persuasion", "autor": "Jane Austen"}
]   
#EJ 4
def libros_de(catalogo, autor):
    titulos = []
    for libro in catalogo:
        if libro["autor"] == autor:
            titulos.append(libro["titulo"])
    return titulos
print(libros_de(Libros, "Jane Austen"))

#EJ 5: Cuantos libros encuentra
Libros_encontrados = libros_de(Libros, autor_buscado)
for titulo in Libros_encontrados:
    print(titulo)
print("Num. libros enocntrados:",len(Libros_encontrados))