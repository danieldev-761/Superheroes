heroes= [
    {"nombre": "Spider-Man", "universo": "Marvel", "poderes": ["fuerza sobrehumana", "agilidad", "sentido arácnido"], "nivel": 85},
    {"nombre": "Iron Man", "universo": "Marvel", "poderes": ["armadura avanzada", "inteligencia", "vuelo"], "nivel": 90},
    {"nombre": "Batman", "universo": "DC", "poderes": ["inteligencia", "habilidades de combate", "tecnología avanzada"], "nivel": 80},
    {"nombre": "Superman", "universo": "DC", "poderes": ["fuerza sobrehumana", "vuelo", "visión de rayos X"], "nivel": 95}
]

equipo= []


    
def mostrar_heroes(heroes):
    print(f"{"-" * 20} LISTA DE SUPERHÉRORES {"-" * 20}")
    
    for i, heroe in enumerate(heroes):
            print(f"{i} Nombre: {heroe['nombre']}")
            print(f" Universo: {heroe['universo']}")
            print(f" Poderes: {', '.join(heroe['poderes'])}")
            print("-" * 20)
            
            
def mostrar_equipo(equipo_lista):
    print("-" * 20 + " EQUIPO ACTUAL " + "-" * 20)
    poder_total = 0
    for heroe in equipo_lista:
        print(f"Nombre: {heroe['nombre']}")
        poder_total += heroe['nivel']
    print(f"Poder total del equipo: {poder_total}")          
            

contador_marvel= 0
contador_dc= 0

while True:             
    print(f"""
        {"-" * 20 + "MENÚ DE OPCIONES" + "-" * 20}  
        
        1. Elegir equipo de superhéroes
        2. Agregar nuevo superhéroe
        3. Salir
        
        
        """)

    opcion= input("Ingrese una opción del menú: \n")

    opc= "si" 

    while opc == "si":


        match opcion:
            
            case "1":
                
                print("HOLA, BIENVENIDO. A CONTINUACIÓN, LA LISTA DE SUPERHÉROES DISPONIBLES:")
                
                mostrar_heroes(heroes)
                
                
                indice= int(input("Ingrese el número de héroe a añadir (0, 1, 2, 3...)"))
                
                
                
                if indice >=0 and indice<= len(heroes) :
                    
                    heroe= heroes[indice]
                                        
                    if heroe["nombre"] == equipo["nombre"]:
                            
                        print("Error: el héroe ya está en el equipo")
                        
                
                    else:
                    
    
                        equipo.append(heroe)
                        print(f"{heroe['nombre']} ha sido agregado al equipo")
                        
                        if heroe['universo'] == "Marvel":
                            contador_marvel += 1
                        else:
                            contador_dc += 1
                
                else:
                    print("Error: índice menor a 0 o no existe")
                    
                    
                for heroe in enumerate(equipo):
                    mostrar_heroes(heroes)
                    
                    
                
                
                opc= input("¿Quiere agregar otro héroe más a su equipo? \n")
                
                print("Equipo actual:")
                
                poder_total= 0
                
                mostrar_equipo(equipo)
                
                print(f"Cantidad de héroes= Marvel: {contador_marvel} | DC: {contador_dc}")
                

                
                
                
            case "2":
                print("AGREGAR SUPERHÉROE")
                
                nombre= input("Ingrese el nombre del superhéroe: \n")
                universo= input("Ingrese el universo del superhéroe: \n")
                poderes= input("Ingrese los poderes del superhéroe (separados por comas): \n").split(",")
                
                try:
                    nivel = int(input("Ingrese el nivel de poder del superhéroe (1-100): \n"))
                    
                except ValueError:
                    print("Nivel inválido, se asignará 0")
                    nivel = 0
                    
                nuevo = {"nombre": nombre, "universo": universo, "poderes": poderes, "nivel": nivel}
                heroes.append(nuevo)
                print("Superhéroe agregado:")
                print(nuevo)
                
            case "3":
                print("Saliendo")
                
            case _:
                print("Error de opcion")



        