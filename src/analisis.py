from pathlib import Path

def main():
    import sys
    if len(sys.argv) < 2:
        print("Uso: python src/analisis.py <ruta_excel>")
        raise SystemExit(1)
    ruta = Path(sys.argv[1])
    if not ruta.exists():
        print(f"No existe: {ruta}")
        raise SystemExit(2)
    # TODO: leer Excel y hacer análisis
    print(f"Leído: {ruta} (implementa aquí tu lógica)")

if __name__ == "__main__":
    main()
