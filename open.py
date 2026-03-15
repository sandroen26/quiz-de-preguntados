import json
import random  # Para mezclar preguntas

# 1️⃣ Cargar preguntas desde el archivo JSON
with open("preguntas.json", encoding="utf-8") as f:
    preguntas = json.load(f)

# 2️⃣ Mezclar las preguntas
random.shuffle(preguntas)

# 3️⃣ Inicializar puntaje
puntaje = 0

# 4️⃣ Recorrer todas las preguntas
for idx, pregunta in enumerate(preguntas, 1):
    print(f"\nPregunta {idx} - Categoría: {pregunta['categoria']}")
    print(pregunta["pregunta"])
    
    # Mezclar opciones también para que no siempre sea la misma letra
    opciones = pregunta["opciones"].copy()
    random.shuffle(opciones)
    
    # Mostrar opciones numeradas
    for i, opcion in enumerate(opciones, 1):
        print(f"{i}. {opcion}")
    
    # Pedir respuesta al jugador
    while True:
        try:
            eleccion = int(input("Escribe el número de tu respuesta: "))
            if 1 <= eleccion <= len(opciones):
                break
            else:
                print("Número fuera de rango, intenta de nuevo.")
        except ValueError:
            print("Debes escribir un número válido.")
    
    # Verificar respuesta
    if opciones[eleccion - 1] == pregunta["respuesta"]:
        print("¡Correcto!")
        puntaje += 1
    else:
        print(f"Incorrecto. La respuesta correcta era: {pregunta['respuesta']}")

# 5️⃣ Mostrar resultado final
print(f"\n¡Juego terminado! Tu puntaje final es: {puntaje}/{len(preguntas)}")