import random
import itertools

print("====================================================")
print("🧠 INTELIGENCIA ARTIFICIAL: MASTERMIND INVERSO 🧠")
print("====================================================")
print("Piensa un codigo de 4 digitos unicos (ej: 1234).")
print("Dale pistas a la I.A. tras cada intento.")
print("====================================================\n")

# Generar todas las combinaciones posibles de 4 dígitos únicos (0-9)
todas_combinaciones = list(itertools.permutations("0123456789", 4))
todas_combinaciones = ["".join(p) for p in todas_combinaciones]

intentos = 0

while todas_combinaciones:
    # La I.A. elige el primer candidato viable del árbol de decisión
    intento_ia = todas_combinaciones[0]
    intentos += 1
    
    print(f"🤖 Intento #{intentos} de la I.A.: {intento_ia}")
    
    # El usuario da feedback a la I.A.
    perfectos = int(input("¿Cuantos digitos estan en la posicion CORRECTA? (0-4): "))
    if perfectos == 4:
        print(f"\n🎉 ¡La I.A. ha ganado en {intentos} intentos! El codigo era {intento_ia}.")
        break
        
    correctos_pos_erronea = int(input("¿Cuantos digitos son correctos pero en posicion ERRONEA? (0-4): "))
    
    # Algoritmo de poda de búsqueda combinatoria (Poda el árbol de soluciones)
    nuevas_combinaciones = []
    for candidato in todas_combinaciones:
        # Calcular simulación de feedback
        sim_perfectos = sum(1 for i in range(4) if candidato[i] == intento_ia[i])
        sim_erroneos = sum(1 for i in range(4) if candidato[i] in intento_ia) - sim_perfectos
        
        # Si el candidato daría las mismas pistas, sobrevive a la poda
        if sim_perfectos == perfectos and sim_erroneos == correctos_pos_erronea:
            nuevas_combinaciones.append(candidato)
            
    todas_combinaciones = nuevas_combinaciones

    if not todas_combinaciones:
        print("\n❌ Error: Las pistas dadas son contradictorias. No quedan opciones viables.")
