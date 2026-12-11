# 5. Evaluación de accesibilidad

Responsable: Ignacio Tabilo

Revisamos el prototipo web de la Unidad 2 con WCAG 2.2 nivel AA como referencia, en las seis pantallas y en modo claro y oscuro (10-12-2026). Usamos cuatro técnicas; cada hallazgo indica cuál.

| Técnica | Cómo se aplicó | Evidencia |
| --- | --- | --- |
| T1. Navegación por teclado | Recorrido solo con Tab, Mayús+Tab, Enter, Espacio, Esc y flechas. Un script registró el elemento con foco tras cada pulsación | [resultados/teclado-resultados.json](resultados/teclado-resultados.json), capturas `teclado-*.png` |
| T2. Contraste de color | Fórmula de contraste de WCAG aplicada a 32 pares de colores tomados del CSS | [contraste.csv](contraste.csv), [scripts/contraste.py](scripts/contraste.py) |
| T3. Revisión automatizada | axe-core 4.14.1 en 6 pantallas × 2 modos, reglas WCAG A/AA y buenas prácticas | [resultados/axe-resultados.json](resultados/axe-resultados.json) |
| T4. Ampliación de texto y objetivos táctiles | Letra al máximo en la vista celular y medición del tamaño de cada control | [resultados/escala-texto.json](resultados/escala-texto.json), [resultados/objetivos-tactiles.json](resultados/objetivos-tactiles.json) |

No se probó con lector de pantalla (NVDA o TalkBack); queda pendiente.

## Resumen de hallazgos

El detalle completo está en [hallazgos-accesibilidad.csv](hallazgos-accesibilidad.csv). Severidad con la misma escala de 0 a 4 del apartado 2.

| ID | Técnica | Criterio WCAG | Hallazgo | Severidad |
| --- | --- | --- | --- | --- |
| AC-01 | T1 | 2.4.3 | Al activar "Escuchar" con teclado, el foco se pierde | 3 |
| AC-02 | T1 | 2.1.1, 2.5.7 | La diapositiva ampliada solo se desplaza arrastrando | 3 |
| AC-03 | T1 | 2.4.2, 2.4.3 | Al cambiar de pantalla, el foco queda en el cuerpo y el título no cambia | 2 |
| AC-04 | T1 | 2.4.3 | Esc cierra el panel pero el foco no vuelve a Aa | 2 |
| AC-05 | T2 | 1.4.11 | Indicador de foco naranjo bajo 3:1 en modo claro (2,08:1) | 2 |
| AC-06 | T2 | 1.4.11 | Interruptor apagado bajo 3:1 (2,54:1) y sin texto de estado | 2 |
| AC-07 | T2 | 1.4.11 | Borde del campo del foro bajo 3:1 (1,21:1 y 1,57:1) | 2 |
| AC-08 | T2 | 1.4.3 | Marca ✓ verde bajo 4,5:1 (4,38:1) | 1 |
| AC-09 | T3 | 2.5.3 | El nombre accesible de A− y A+ no contiene el texto visible | 2 |
| AC-10 | T3 | Buena práctica | Dos regiones de navegación sin nombre | 1 |
| AC-11 | T4 | 1.4.4 y RF2 | La letra llega a 150 % y el panel no crece | 2 |
| AC-12 | T4 | 2.5.8 y 7.2 | Ningún control del panel llega a 44 × 44 px | 2 |

Total: 2 de severidad 3, 8 de severidad 2 y 2 de severidad 1. Comparten causa: HE-07 con AC-06 y AC-11, y HE-03 con AC-12.

## Cómo repetir la evaluación

Requisitos: Python 3.10 o superior y Node.js 18 o superior. Desde esta carpeta (en Windows, cambie `python` por `py` y `/` por `\`):

```bash
python -m pip install playwright
python -m playwright install chromium
npm install axe-core@4.14.1
python scripts/audit.py ../../08-prototipado/prototipo/index.html resultados-nuevos node_modules/axe-core/axe.min.js
python scripts/contraste.py resultados-nuevos/contraste.csv
python scripts/comparar.py resultados-nuevos
```

`audit.py` tarda uno o dos minutos y termina escribiendo `ok`. Usa el Chromium de Playwright; para usar Chrome, defina la variable `CHROME_PATH` con su ruta. `comparar.py` indica si cada resultado nuevo es igual al entregado. `voz-resultados.json` puede salir distinto en un computador que tiene voces en español instaladas, lo que es esperable: HE-01 solo ocurre cuando no hay voz. `node_modules`, `package.json`, `package-lock.json` y `resultados-nuevos` están en `.gitignore` y no se suben.

## Referencias

- Deque Systems. (s.f.). *axe-core* (versión 4.14.1) [Software]. GitHub. https://github.com/dequelabs/axe-core
- Microsoft. (s.f.). *Playwright* (versión 1.63.0) [Software]. https://playwright.dev
- World Wide Web Consortium. (2024, 12 de diciembre). *Web Content Accessibility Guidelines (WCAG) 2.2* [Recomendación del W3C]. https://www.w3.org/TR/WCAG22/
