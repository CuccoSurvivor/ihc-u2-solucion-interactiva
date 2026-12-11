"""Cálculo de contraste WCAG 2.x (luminancia relativa) para los pares de color del prototipo.
Uso: python3 -I contraste.py <salida.csv>
Los colores se tomaron del CSS de 08-prototipado/prototipo/index.html (variables --bg, --surface, etc.).
"""
import csv, sys
try:
    sys.stdout.reconfigure(encoding="utf-8")  # consola de Windows
except Exception:
    pass

def lum(hexc):
    hexc = hexc.lstrip('#')
    r, g, b = (int(hexc[i:i + 2], 16) / 255 for i in (0, 2, 4))
    f = lambda c: c / 12.92 if c <= 0.04045 else ((c + 0.055) / 1.055) ** 2.4
    return 0.2126 * f(r) + 0.7152 * f(g) + 0.0722 * f(b)

def ratio(a, b):
    la, lb = sorted((lum(a), lum(b)), reverse=True)
    return (la + 0.05) / (lb + 0.05)

# (id, modo, elemento, primer plano, fondo, tipo, umbral, criterio)
T, N, I = "texto normal", "no textual", "no textual (borde no exigible)"
PARES = [
    ("C01", "Claro", "Texto principal sobre tarjeta", "#1d2433", "#ffffff", T, 4.5, "1.4.3"),
    ("C02", "Claro", "Texto principal sobre fondo de página", "#1d2433", "#f5f6f8", T, 4.5, "1.4.3"),
    ("C03", "Claro", "Texto secundario (meta, código de curso) sobre tarjeta", "#555e70", "#ffffff", T, 4.5, "1.4.3"),
    ("C04", "Claro", "Texto secundario (pista, migas) sobre fondo de página", "#555e70", "#f5f6f8", T, 4.5, "1.4.3"),
    ("C05", "Claro", "Texto secundario sobre fila resaltada (hover)", "#555e70", "#e7eefc", T, 4.5, "1.4.3"),
    ("C06", "Claro", "Enlaces y botón Aa (azul) sobre tarjeta", "#2b59c3", "#ffffff", T, 4.5, "1.4.3"),
    ("C07", "Claro", "Enlaces de migas sobre fondo de página", "#2b59c3", "#f5f6f8", T, 4.5, "1.4.3"),
    ("C08", "Claro", "Texto blanco en botón primario (Escuchar, Publicar)", "#ffffff", "#2b59c3", T, 4.5, "1.4.3"),
    ("C09", "Claro", "Frase en lectura (resaltado amarillo)", "#1d2433", "#fff1a8", T, 4.5, "1.4.3"),
    ("C10", "Claro", "Marca verde de guardado (✓, 12 px negrita) sobre panel", "#1f8a4c", "#ffffff", T, 4.5, "1.4.3"),
    ("C11", "Claro", "Interruptor apagado (fondo) contra panel", "#9aa3b2", "#ffffff", N, 3.0, "1.4.11"),
    ("C12", "Claro", "Borde de botones de velocidad contra panel", "#dde1e8", "#ffffff", I, 3.0, "1.4.11"),
    ("C13", "Claro", "Borde del campo de respuesta (foro) contra fondo de página", "#dde1e8", "#f5f6f8", N, 3.0, "1.4.11"),
    ("C14", "Claro", "Indicador de foco (naranjo) contra tarjeta blanca", "#f0a500", "#ffffff", N, 3.0, "1.4.11"),
    ("C15", "Claro", "Indicador de foco (naranjo) contra fondo de página", "#f0a500", "#f5f6f8", N, 3.0, "1.4.11"),
    ("C16", "Claro", "Texto del marcador de posición del campo de respuesta", "#757575", "#ffffff", T, 4.5, "1.4.3"),
    ("O01", "Oscuro", "Texto principal sobre tarjeta", "#e8eaed", "#1c1f24", T, 4.5, "1.4.3"),
    ("O02", "Oscuro", "Texto principal sobre fondo de página", "#e8eaed", "#121417", T, 4.5, "1.4.3"),
    ("O03", "Oscuro", "Texto secundario sobre tarjeta", "#aab1bd", "#1c1f24", T, 4.5, "1.4.3"),
    ("O04", "Oscuro", "Enlaces y botón Aa (azul claro) sobre tarjeta", "#8fb0ff", "#1c1f24", T, 4.5, "1.4.3"),
    ("O05", "Oscuro", "Texto oscuro en botón primario", "#0d1526", "#8fb0ff", T, 4.5, "1.4.3"),
    ("O06", "Oscuro", "Frase en lectura (resaltado)", "#fff6c7", "#4a4320", T, 4.5, "1.4.3"),
    ("O07", "Oscuro", "Interruptor apagado (fondo) contra panel", "#9aa3b2", "#1c1f24", N, 3.0, "1.4.11"),
    ("O08", "Oscuro", "Borde de botones de velocidad contra panel", "#323843", "#1c1f24", I, 3.0, "1.4.11"),
    ("O10", "Oscuro", "Borde del campo de respuesta (foro) contra fondo de página", "#323843", "#121417", N, 3.0, "1.4.11"),
    ("O09", "Oscuro", "Indicador de foco (naranjo) contra tarjeta", "#f0a500", "#1c1f24", N, 3.0, "1.4.11"),
    ("V01", "Clase en vivo", "Texto secundario (participantes, ayuda de zoom)", "#aab1bd", "#0f1115", T, 4.5, "1.4.3"),
    ("V02", "Clase en vivo", "Borde de botones de zoom contra fondo", "#3a404c", "#0f1115", I, 3.0, "1.4.11"),
    ("U01", "Paleta informe U2 (Tabla 16)", "Texto claro declarado", "#1a1a1a", "#ffffff", T, 4.5, "1.4.3"),
    ("U02", "Paleta informe U2 (Tabla 16)", "Botones claro declarados", "#1f3a93", "#ffffff", T, 4.5, "1.4.3"),
    ("U03", "Paleta informe U2 (Tabla 16)", "Texto oscuro declarado", "#e6e6e6", "#404040", T, 4.5, "1.4.3"),
    ("U04", "Paleta informe U2 (Tabla 16)", "Botones oscuro declarados", "#93b7ff", "#404040", T, 4.5, "1.4.3"),
]

with open(sys.argv[1], "w", newline="", encoding="utf-8") as fh:
    w = csv.writer(fh)
    w.writerow(["id", "modo", "elemento", "primer_plano", "fondo", "tipo", "contraste", "minimo_AA", "criterio_WCAG", "resultado"])
    for pid, modo, el, fg, bg, tipo, umb, crit in PARES:
        r = ratio(fg, bg)
        w.writerow([pid, modo, el, fg, bg, tipo, f"{r:.2f}".replace('.', ','), f"{umb:.1f}".replace('.', ','), crit,
                    "Cumple" if r >= umb else ("Bajo 3:1, no exigible: el texto identifica el control" if tipo == I else "No cumple")])
        print(f"{pid} {r:5.2f} {'OK ' if r >= umb else 'NO '} {el}")
