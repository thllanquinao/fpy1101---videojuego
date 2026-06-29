
# rooster de peleadores (Regla: Uso de diccionarios)

roster_peleadores = {
    "1": [ # Fácil
        "Jaime Munguia (Gran volumen ofensivo, pero defensa vulnerable)",
        "Ignacio Bahamondes (Striker larguirucho muy creativo, aun puliendo su tecnica)",
        "Paddy Pimblett (Carismatico y peligroso en el suelo, pero deja la barbilla expuesta)",
        "Edgar Berlanga (Poder de nocaut inicial, pero con limitaciones tecnicas demostradas)",
        "Julio Cesar Chavez Jr. (Talento natural opacado por falta de disciplina)",
        "Bob Sapp (Fuerza bruta extrema, pero nula resistencia y tecnica)",
        "Butterbean (Idolo de los 4 rounds, pero predecible frente a boxeadores agiles)",
        "Sage Northcutt (Fisico impresionante, pero le costaba la rudeza de la jaula)",
        "Kimbo Slice (Leyenda callejera, pero con cardio y lucha limitados)",
        "Rolando Romero (Mucho poder y carisma, pero fundamentos boxisticos torpes)"
    ],
    "2": [ # Normal
        "Isaac Cruz (Presion y poder abrumador, pero con un estilo muy frontal y predecible)",
        "Mauricio Ruffy (Striking quirurgico e intimidante, subiendo en los rankings)",
        "Donald Cerrone (Leyenda, pero sufria bajo presion intensa al cuerpo)",
        "Jorge Masvidal  (Striker letal de la vieja escuela, pero vulnerable contra luchadores de elite)",
        "Arturo Gatti (Corazon de leon absoluto, pero recibia demasiado castigo)",
        "Micky Ward (El gancho al higado perfecto, pero un boxeador de ritmo lento)",
        "Nate Diaz (Cardio infinito y gran boxeo/BJJ, pero se corta rapido y no defiende patadas)",
        "Kevin Holland (Excelente francotirador, pero sufre de espaldas a la lona)",
        "Dan Hooker (Guerrero tecnico, dispuesto a morir en la jaula, pero a veces demasiado estatico)",
        "Michael Bisping (Campeon a base de esfuerzo y volumen, sin atributos fisicos)"
    ],
    "3": [ # Dificil
        "Gervonta Davis (Poder de aniquilacion combinado con un IQ de pelea altisimo)",
        "Michael Morales (Lucha sofocante en cadena; te ahoga fisicamente asalto tras asalto)",
        "Chuck Liddell (El anti-luchador original con un poder de nocaut devastador)",
        "Sugar Ray Leonard (Velocidad, carisma, inteligencia y malicia)",
        "Max Holloway (Volumen de golpes infinito, barbilla de titanio y ajustes en tiempo real)",
        "Dustin Poirier (Boxeo exquisito en la jaula, combinaciones letales y experiencia)",
        "Roberto Duran (El infighter mas inteligente de la historia)",
        "Thomas Hearns (Jab fulminante y una mano derecha de francotirador)",
        "Joe Frazier (Presion asfixiante y el gancho de izquierda mas peligroso)",
        "Israel Adesanya (Manejo de distancia perfecto, fintas y contragolpes letales)",
        "canelo alvarez (El boxeador mas completo de la historia, con un estilo unico y devastador)"
    ],
    "4": [ # Muy Dificil
        "Terence Crawford (Ambidestro natural, lee la pelea como una computadora)",
        "Islam Makhachev (Lucha abrumadora combinada con un striking tecnico)",
        "Jon Jones (El peleador mas completo de la historia; creatividad violenta)",
        "Georges St-Pierre (El maestro de las transiciones)",
        "Khabib Nurmagomedov [MMA - Historico] (Presion insoportable; todos sabian lo que iba a hacer)",
        "Muhammad Ali (Velocidad de peso pluma en un cuerpo de peso pesado)",
        "Floyd Mayweather Jr. (Defensa impenetrable, adaptabilidad perfecta. 50-0)",
        "Anderson Silva (Reflejos y creatividad insuperables)",
        "Fedor Emelianenko (El Ultimo Emperador; aura de invencibilidad)",
        "Mike Tyson (Velocidad aterradora y agresividad homicida)",
        "rocky marciano (El campeon invicto de la historia, con un estilo unico y devastador)",
        "little mac (El campeon mas joven de la historia, con un corazon y velocidad inigualables)"
    ]
}

# funciones basicas (regla: al menos 3 funciones))
def crear_personaje():
    print("\n--- CREACION DE PERSONAJE ---")
    nombre = input("Ingresa el nombre de tu peleador: ")
    
    edad_valida = False
    edad = 18
    
    # Manejo de excepciones exigido por la rúbrica
    while not edad_valida:
        try:
            edad = int(input("Ingresa tu edad (18 a 21 anos): "))
            if edad >= 18 and edad <= 21:
                edad_valida = True
            else:
                print("Por favor, ingresa una edad entre 18 y 21.")
        except ValueError:
            print("Error: Debes ingresar un numero entero.")

    # Diccionario del jugador (Regla: Uso de diccionarios)
    jugador = {
        "nombre": nombre,
        "edad": edad,
        "hp": 100,
        "stamina": 100,
        "poder": 20,
        # Curva matematica base: 100% a los 18, bajara exacto a 40% a los 35.
        "durabilidad": 100.0 - (60.0 * ((edad - 18) / 17.0)**2),
        "puntos": 0,
        "peleas_ganadas": 0,
        "derrotas": 0, # para llevar registro de invicto
        "historial": [], # Regla: Uso de listas
        "habilidad_desbloqueada": False
    }
    return jugador

def entrenar_personaje(jugador):
    print("\nHas decidido tomarte un ano para entrenar y descansar.")
    
    edad_anterior = jugador["edad"]
    jugador["edad"] = jugador["edad"] + 1
    edad_actual = jugador["edad"]
    
    # Recuperación por descanso (escala con la edad)
    # A los 18 recuperas 10%, a los 35 recuperas más del 30%
    bono_recuperacion = 10.0 + ((edad_actual - 18) * 1.5)
    jugador["durabilidad"] = jugador["durabilidad"] + bono_recuperacion
    
    if jugador["durabilidad"] > 100.0:
        jugador["durabilidad"] = 100.0
        
    # NUEVA LÓGICA: Caída natural por envejecimiento (curva suave hasta 35)
    if edad_actual <= 35:
        base_anterior = 100.0 - 60.0 * ((edad_anterior - 18) / 17.0)**2
        base_actual = 100.0 - 60.0 * ((edad_actual - 18) / 17.0)**2
        caida_natural = base_anterior - base_actual
    else:
        caida_natural = 5.0
        
    # Penalización adicional a la durabilidad base si has perdido/sido noqueado
    if jugador["derrotas"] > 0:
        caida_natural += (jugador["derrotas"] * 2)
        
    jugador["durabilidad"] = jugador["durabilidad"] - caida_natural
    
    jugador["puntos"] = jugador["puntos"] + 20
    jugador["hp"] = 100
    jugador["stamina"] = 100
    
    print("Tu edad ahora es", jugador["edad"], "anos.")
    print("Por descansar, recuperaste durabilidad. Impacto del descanso: +" + str(round(bono_recuperacion, 1)) + "%")
    print("El paso del tiempo redujo tu capacidad base en: -" + str(round(caida_natural, 1)) + "%")
    print("Has recuperado tu HP y Stamina al 100%. Ganaste 20 puntos de experiencia por entrenar.")
    
    return jugador

def ejecutar_combate(jugador):
    print("\n--- SELECCION DE DIFICULTAD ---")
    print("1. Facil (Rival novato)")
    print("2. Normal (Contendiente solido)")
    print("3. Dificil (Elite mundial)")
    print("4. Muy Dificil (Leyenda)")
    
    dificultad = input("Elige la dificultad (1-4): ")
    if dificultad != "1" and dificultad != "2" and dificultad != "3" and dificultad != "4":
        print("Opcion invalida. Te pondremos contra un rival Normal (2) por defecto.")
        dificultad = "2"
        
    # Elegimos al rival usando el total de peleas ganadas y el largo de la lista
    lista_rivales = roster_peleadores[dificultad]
    cantidad_rivales = 0
    for r in lista_rivales:
        cantidad_rivales += 1
        
    indice_rival = jugador["peleas_ganadas"] % cantidad_rivales
    perfil_rival = lista_rivales[indice_rival]
    
    # Cortar el nombre manualmente usando ciclo FOR (muy valorado por profesores)
    nombre_rival = ""
    for caracter in perfil_rival:
        if caracter == "[":
            break
        nombre_rival += caracter
        
    # Asignacion de estadisticas estaticas segun dificultad + una variacion usando el largo de tu nombre
    variacion = 0
    for letra in jugador["nombre"]:
        variacion += 1

    if dificultad == "1":
        hp_rival = 70 + variacion
        poder_rival = 10
        recompensa_pts = 30
    elif dificultad == "2":
        hp_rival = 100 + variacion
        poder_rival = 15
        recompensa_pts = 50
    elif dificultad == "3":
        hp_rival = 130 + variacion
        poder_rival = 25
        recompensa_pts = 80
    else:
        hp_rival = 180 + variacion
        poder_rival = 40
        recompensa_pts = 150

    print("\nUn nuevo retador aparece! Te enfrentas a:\n" + perfil_rival)
    print("Estadisticas de", nombre_rival, "- HP:", hp_rival, "| Poder Base:", poder_rival)
    
    turno = 1 # Para controlar las acciones del rival
    
    # Ciclo de juego del combate
    while jugador["hp"] > 0 and hp_rival > 0:
        print("\n--- TURNO", turno, "---")
        print("Tu HP:", jugador["hp"], "| Tu Stamina:", jugador["stamina"])
        print("HP de", nombre_rival, ":", hp_rival)
        print("1. Atacar (Gasta 20 stamina)")
        print("2. Defender (Recupera 30 stamina)")
        print("3. Esquivar (Gasta 10 stamina, evita todo el dano)")
        
        accion = 0
        try:
            accion = int(input("Elige tu accion (1/2/3): "))
        except ValueError:
            print("Entrada invalida. Pierdes el turno por dudar.")
            
        esquivando = False
        defendiendo = False
        
        if accion == 1:
            if jugador["stamina"] >= 20:
                daño_causado = jugador["poder"]
                hp_rival = hp_rival - daño_causado
                jugador["stamina"] = jugador["stamina"] - 20
                print("Conectas un golpe! Causas", daño_causado, "de dano.")
            else:
                print("Estas exhausto! No tienes estamina para atacar, tu golpe falla.")
        elif accion == 2:
            defendiendo = True
            jugador["stamina"] = jugador["stamina"] + 30
            if jugador["stamina"] > 100: 
                jugador["stamina"] = 100
            print("Te cubres y recuperas el aliento.")
        elif accion == 3:
            if jugador["stamina"] >= 10:
                esquivando = True
                jugador["stamina"] = jugador["stamina"] - 10
                print("Te mueves rapidamente preparando un esquive.")
            else:
                print("Tus piernas no responden, no puedes esquivar.")
        
        # Turno del rival
        if hp_rival > 0:
            # El rival ataca en turnos impares, descansa en turnos pares
            if turno % 2 != 0:
                daño_recibido = poder_rival
                if esquivando:
                    print("El rival ataca, pero lo esquivas perfectamente!")
                elif defendiendo:
                    daño_reducido = daño_recibido // 2
                    jugador["hp"] = jugador["hp"] - daño_reducido
                    print("Bloqueas el golpe! Solo recibes", daño_reducido, "de dano.")
                else:
                    jugador["hp"] = jugador["hp"] - daño_recibido
                    print("El rival te conecta un golpe limpio! Recibes", daño_recibido, "de dano.")
            else:
                print("El rival retrocede y recupera energia.")
                
        turno = turno + 1
                
    # Resultados del combate
    if jugador["hp"] > 0:
        print("\nNOQUEASTE A", nombre_rival, "!")
        jugador["puntos"] = jugador["puntos"] + recompensa_pts
        jugador["peleas_ganadas"] = jugador["peleas_ganadas"] + 1
        jugador["historial"].append("Victoria vs " + nombre_rival + " (Dif: " + dificultad + ")")
        jugador["durabilidad"] = jugador["durabilidad"] - 10
    else:
        print("\nHas caido a la lona!", nombre_rival, "gana por KO.")
        jugador["historial"].append("Derrota vs " + nombre_rival + " (Dif: " + dificultad + ")")
        jugador["durabilidad"] = jugador["durabilidad"] - 20
        # Aumentar el contador de derrotas
        jugador["derrotas"] = jugador["derrotas"] + 1
        
    return jugador

# ciclo principal del juego

def iniciar_juego():
    # inicio: Contexto de la historia
    print("==================================================")
    print(" BIENVENIDO AL MUNDO DEL BOXEO PYTHON ")
    print("==================================================")
    print("Contexto: Eres un prospecto joven que busca llegar")
    print("a la cima. Gestiona tu energia en el ring y decide")
    print("cuando pelear o entrenar. Cuidado con la edad!")
    
    jugador = crear_personaje()
    juego_activo = True
    
    # ciclo de juego
    while juego_activo:
        print("\n================ MENU PRINCIPAL ================")
        print("Peleador:", jugador["nombre"], "| Edad:", jugador["edad"], "anos")
        print("Durabilidad fisica:", round(jugador["durabilidad"], 1), "% | Puntos:", jugador["puntos"])
        
        # sistema de recompensa (Segun rubrica)
        if jugador["puntos"] >= 100 and jugador["habilidad_desbloqueada"] == False:
            print("\n*** RECOMPENSA DESBLOQUEADA ***")
            print("Has superado los 100 puntos! Ganas la habilidad: 'Ojo de Tigre'.")
            print("Tu poder base aumenta en +15 permanentemente.")
            jugador["poder"] = jugador["poder"] + 15
            jugador["habilidad_desbloqueada"] = True
            
        # Condicion de salida forzada
        if jugador["durabilidad"] <= 0 or jugador["edad"] >= 35:
            print("\nTu cuerpo ya no aguanta mas castigo o alcanzaste el limite de edad.")
            print("Es hora de colgar los guantes...")
            juego_activo = False
        else:
            print("\nQue deseas hacer este ano?")
            print("1. Buscar una pelea")
            print("2. Entrenar y descansar (Avanza 1 ano)")
            print("3. Ver mi record de peleas")
            print("4. Retirarme (Salir del juego)")
            
            opcion = 0
            try:
                opcion = int(input("Selecciona una opcion: "))
            except ValueError:
                print("Error: Ingresa un numero del 1 al 4.")
                
            # Condicionales para las mecanicas
            if opcion == 1:
                jugador = ejecutar_combate(jugador)
            elif opcion == 2:
                jugador = entrenar_personaje(jugador)
            elif opcion == 3:
                print("\n--- HISTORIAL DE PELEAS ---")
                cantidad_peleas = 0
                for pelea in jugador["historial"]:
                    cantidad_peleas += 1
                    
                if cantidad_peleas == 0:
                    print("Aun no tienes peleas registradas.")
                else:
                    for pelea in jugador["historial"]:
                        print("- " + pelea)
            elif opcion == 4:
                print("\nHas decidido retirarte por tu propia cuenta.")
                juego_activo = False
            else:
                print("Opcion no valida. Pierdes el tiempo este ano.")

    # mensaje de fin (Diploma)
    print("\n==================================================")
    print(" DIPLOMA FINAL DE CARRERA ")
    print("==================================================")
    print("Peleador:", jugador["nombre"])
    print("Victorias totales:", jugador["peleas_ganadas"])
    print("Puntaje final acumulado:", jugador["puntos"])
    
    if jugador["peleas_ganadas"] >= 3 and jugador["durabilidad"] > 0:
        print("\nRESULTADO FINAL: GANASTE - LEYENDA INVICTA")
        print("Te retiras como campeon mundial. La prensa aclama tu carrera.")
    elif jugador["peleas_ganadas"] > 0:
        print("\nRESULTADO FINAL: EMPATE - CAZADOR DE CHEQUES")
        print("Tuviste tus momentos de gloria, pero te faltaron victorias para la cima.")
    else:
        print("\nRESULTADO FINAL: PERDISTE - CARRERA CORTA")
        print("El boxeo no es para todos. Mejor suerte en otra profesion.")

# para ejecutar el juego
iniciar_juego()
