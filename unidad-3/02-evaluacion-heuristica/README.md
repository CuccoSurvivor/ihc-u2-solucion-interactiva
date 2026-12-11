# 2. Evaluación heurística

Responsable: Ignacio Tabilo

Aplicamos las 10 heurísticas de Nielsen (1994) a la versión web del prototipo de la Unidad 2 (`08-prototipado/prototipo/index.html`, rama `main`, revisada el 10-12-2026). La revisión se hizo en Google Chrome, en vista computador y celular y en modo claro y oscuro, recorriendo las seis pantallas y los cinco pasos de la tarea principal, además del dictado (P5) y el zoom de la clase en vivo (P6).

La severidad usa la escala de 0 a 4 de Nielsen: 0, no es problema; 1, estético; 2, menor; 3, mayor; 4, catástrofe. Para cada hallazgo se registró la frecuencia, el impacto y la persistencia.

## Archivos

| Archivo | Contenido |
| --- | --- |
| [hallazgos-heuristicos.csv](hallazgos-heuristicos.csv) | Los 11 hallazgos con heurística, pantalla, paso de la tarea, evidencia, frecuencia, impacto, persistencia, severidad y recomendación |
| [capturas](capturas) | Capturas que respaldan los hallazgos |
| [evidencia/voz-resultados.json](evidencia/voz-resultados.json) | Resultado de probar la lectura en voz alta sin voces y el dictado sin micrófono |

Los scripts que generaron la evidencia están en [`../05-evaluacion-accesibilidad/scripts`](../05-evaluacion-accesibilidad/scripts).

## Resumen de hallazgos

| ID | Heurística | Hallazgo | Severidad |
| --- | --- | --- | --- |
| HE-01 | H1, H9 | Sin voz en español, «Escuchar» muestra «Leyendo…» pero no suena nada ni hay aviso | 3 |
| HE-02 | H9, H1 | Si el micrófono falla, se escribe un texto de ejemplo y aparece «Listo» | 3 |
| HE-03 | H6, H2 | En el celular el botón muestra solo «Aa», sin la palabra «Accesibilidad» | 2 |
| HE-04 | H10 | El panel no indica dónde están el dictado ni el zoom | 2 |
| HE-05 | H7 | La lectura siempre parte desde el título; no se puede elegir párrafo ni saltar frases | 2 |
| HE-06 | H1 | «Publicar» en el foro no responde | 2 |
| HE-07 | H4 | El prototipo no aplica decisiones del apartado 7 de la Unidad 2 (modo oscuro, texto de estado, subrayado) | 2 |
| HE-08 | H3, H5 | «Restablecer» borra todo sin confirmar ni permitir deshacer | 2 |
| HE-09 | H1, H4 | El aviso «Guardado en tu cuenta» está fijo y no confirma ningún cambio | 1 |
| HE-10 | H8 | En el celular la pista sobre el botón Aa se parte en tres columnas | 1 |
| HE-11 | H2 | «Calendario», «Mensajes» y otros cursos vuelven a Inicio sin aviso | 1 |

Total: 2 de severidad 3, 6 de severidad 2 y 3 de severidad 1.

## Nota para la prueba con usuarios (apartado 3)

HE-01 y HE-02 aparecen cuando el navegador no tiene voz en español o no puede usar el micrófono. Para que la prueba mida el diseño y no fallas del prototipo, conviene usar Chrome o Edge con una voz en español instalada y revisar el permiso del micrófono antes de cada sesión.

## Referencias

- Nielsen, J. (1994a, 24 de abril). *10 usability heuristics for user interface design*. Nielsen Norman Group. https://www.nngroup.com/articles/ten-usability-heuristics/
- Nielsen, J. (1994b, 1 de noviembre). *Severity ratings for usability problems*. Nielsen Norman Group. https://www.nngroup.com/papers/heuristic/severityrating.html
