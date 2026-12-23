Reproducción del 21/12/2026. El intento de acceso al remoto privado no obtuvo HEAD (fallo de verificación TLS). No se atribuye un commit remoto sin evidencia. Se creó una instantánea git local con el verificador suministrado y el CSV original de casos; se clonó en una carpeta nueva y se ejecutó con un entorno virtual nuevo sin dependencias externas y Python en modo aislado. Commit local de la reproducción: 8c4025f54c4a579d0aebba140b467af1685323f2

Comando: python -I verificar.py evidencia/resultados.csv
Salida:
M03 CVE-2024-3568 verificado
M01 CVE-2026-11816 revisión pendiente
M51 CVE-2026-23949 revisión pendiente
Código de salida: 1. Resultado esperado por los dos casos abiertos. El artefacto es determinista. Semilla 233 para el análisis bootstrap complementario. Ejecución histórica: GitHub Actions #1, job revisar, 7 segundos, según captura conservada. La etiqueta de la corrida de fase 3 corresponde al 20/12/2026 UTC; commit remoto de esa corrida pendiente. Se conservó la tabla bruta sin añadir columnas artificiales.

El paquete reproduce además el análisis a partir de los CSV de entrada. El script B5 comprueba los 41 pares frente al agregado original y recalcula binomial, Shapiro–Wilk, Wilcoxon bilateral por inversión exacta de signos con rangos medios, prueba de signos y McNemar. B6 traza las figuras a partir de sus salidas. La construcción de imágenes Docker y la descarga inicial del Hub no se repitieron en este examen.
