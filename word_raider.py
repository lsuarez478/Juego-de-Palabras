import random
import os

# --- CONFIGURACIÓN Y DATOS ---
ARCHIVO_PUNTUACION = "record_explorador.txt"

BANCO_PALABRAS = {
    "1": { # FÁCIL (4 letras)
        "palabras": ["AGUA", "LUNA", "RUTA", "MAPA", "ORO", "LAVA", "ARCO", "PUMA", "ROCA", "TRAMPA"],
        "intentos": 7,
        "nombre": "EXPLORADOR",
        "multiplicador": 10
    },
    "2": { # NORMAL (5 letras)
        "palabras": ["FUEGO", "SABLE", "COFRE", "RUINA", "PLAYA", "MONTE", "ALTAR", "TIGRE", "LLAVE", "DIOSA"],
        "intentos": 6,
        "nombre": "AVENTURERO",
        "multiplicador": 20
    },
    "3": { # DIFÍCIL (6 letras)
        "palabras": ["TEMPLO", "JUNGLA", "PIEDRA", "VOLCAN", "ESPADA", "MALDITO", "TESORO", "TUMBAS", "ABISMO", "CRISTAL"],
        "intentos": 5,
        "nombre": "MAESTRO",
        "multiplicador": 30
    }
}

# --- FUNCIONES DE SISTEMA ---

def limpiar_pantalla():
    os.system('cls' if os.name == 'nt' else 'clear')

def cargar_puntuacion():
    """Carga la puntuación acumulada desde un archivo."""
    if os.path.exists(ARCHIVO_PUNTUACION):
        with open(ARCHIVO_PUNTUACION, "r") as f:
            try:
                return int(f.read().strip())
            except ValueError:
                return 0
    return 0

def guardar_puntuacion(puntos):
    """Guarda la puntuación actual en un archivo."""
    with open(ARCHIVO_PUNTUACION, "w") as f:
        f.write(str(puntos))

# --- LÓGICA DEL JUEGO ---

def analizar_intento(secreta, intento):
    """Compara el intento con la palabra secreta (Lógica Wordle)."""
    largo = len(secreta)
    resultado = [""] * largo
    letras_secreta = list(secreta) 
    
    # 1. Aciertos exactos (Verdes)
    estado_intento = [None] * largo
    for i in range(largo):
        if intento[i] == secreta[i]:
            estado_intento[i] = f"[{intento[i]}]"
            letras_secreta[i] = None
    
    # 2. Letras existentes (Amarillas) o Fallos (Gris)
    for i in range(largo):
        if estado_intento[i] is None:
            letra = intento[i]
            if letra in letras_secreta:
                estado_intento[i] = f"({letra})"
                letras_secreta[letras_secreta.index(letra)] = None
            else:
                estado_intento[i] = f" {letra} "

    return " ".join(estado_intento)

def seleccionar_dificultad():
    """Menú para elegir nivel."""
    while True:
        limpiar_pantalla()
        print("========================================")
        print("      🏰  W O R D   R A I D E R  🏰     ")
        print("========================================")
        xp = cargar_puntuacion()
        print(f"      🏆 Experiencia Total (XP): {xp}")
        print("========================================")
        print(" SELECCIONA TU NIVEL DE RIESGO:")
        print(" 1. Explorador (4 Letras - 7 Intentos)")
        print(" 2. Aventurero (5 Letras - 6 Intentos)")
        print(" 3. Maestro    (6 Letras - 5 Intentos)")
        print(" 4. Salir de la expedición")
        
        opcion = input("\n > Elige una opción (1-4): ")
        if opcion in ["1", "2", "3"]:
            return BANCO_PALABRAS[opcion]
        elif opcion == "4":
            return None
        else:
            input("Opción no válida. Presiona Enter...")

def jugar_partida(config):
    palabra_secreta = random.choice(config["palabras"])
    intentos = config["intentos"]
    largo_palabra = len(palabra_secreta)
    historial = []
    
    # Mensaje de inicio
    limpiar_pantalla()
    print(f"--- MODO: {config['nombre']} ---")
    print(f"Descifra la palabra de {largo_palabra} letras.")
    print(" [A] = Correcto | (A) = Posición incorrecta |  A  = No existe")
    input("Presiona ENTER para encender la antorcha...")

    while intentos > 0:
        limpiar_pantalla()
        print(f"Modo: {config['nombre']} | Intentos: {'🔥' * intentos}")
        for h in historial:
            print(f"      {h}")
        print("-" * (largo_palabra * 4 + 4))

        entrada = input(f" > Palabra ({largo_palabra} letras): ").upper()

        if len(entrada) != largo_palabra or not entrada.isalpha():
            print(f"⚠️  ¡Debe ser una palabra de {largo_palabra} letras!")
            input("Enter para seguir...")
            continue
        
        resultado_visual = analizar_intento(palabra_secreta, entrada)
        historial.append(resultado_visual)

        if entrada == palabra_secreta:
            # Cálculo de puntaje: (Intentos sobrantes + 1) * Multiplicador
            puntos_ganados = intentos * config["multiplicador"]
            puntos_totales = cargar_puntuacion() + puntos_ganados
            guardar_puntuacion(puntos_totales)
            
            limpiar_pantalla()
            print("\n✨ ¡MISTERIO RESUELTO! ✨")
            print(f"      {resultado_visual}")
            print(f"\nLa palabra era: {palabra_secreta}")
            print(f"Has ganado +{puntos_ganados} XP")
            print(f"🏆 XP TOTAL: {puntos_totales}")
            input("\nPresiona ENTER para volver al menú...")
            return

        intentos -= 1

    # Derrota
    limpiar_pantalla()
    print("💀 LA OSCURIDAD TE HA ALCANZADO 💀")
    print(f"La palabra era: {palabra_secreta}")
    input("\nPresiona ENTER para volver al menú...")

# --- BUCLE PRINCIPAL ---
if __name__ == "__main__":
    while True:
        configuracion = seleccionar_dificultad()
        if configuracion is None:
            print("\n¡Gracias por jugar! Tu XP está a salvo.")
            break
        jugar_partida(configuracion)