import random

def numero_aleatorio(inicio=1, fin=100):
    """
    Genera un número entero aleatorio entre inicio y fin.
    Por defecto: entre 1 y 100.
    """
    return random.randint(inicio, fin)

# Ejemplo de uso:
print(numero_aleatorio())        # Número entre 1 y 100
print(numero_aleatorio(10, 20))  # Número entre 10 y 20
