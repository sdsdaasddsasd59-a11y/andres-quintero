def clasificar_compromiso(duracion, clics):
    """Devuelve el nivel de compromiso de una sesión."""
    if duracion > 180 and clics > 8:
        return "Alto"
    if duracion < 60 or clics < 3:
        return "Bajo"
    return "Medio"


def main():
    # Cada fila contiene: [ID del cliente, duración en segundos, clics].
    sesiones = [
        ["C001", 220, 12],
        ["C002", 45, 10],
        ["C003", 200, 2],
        ["C004", 180, 9],
        ["C005", 60, 3],
        ["C006", 181, 8],
    ]

    print("Informe de compromiso")
    print(f"{'ID del cliente':<16} Nivel de compromiso")
    for id_cliente, duracion, clics in sesiones:
        nivel = clasificar_compromiso(duracion, clics)
        print(f"{id_cliente:<16} {nivel}")


if __name__ == "__main__":
    main()
