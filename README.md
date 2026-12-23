# SIS233 · Verificación de dependencias y mitigaciones
Reproducción del análisis de los CSV de la tesis de Alex Yeferson Apaza Choque. Python 3.12. Desde la raíz:

    python -m venv .venv
    . .venv/bin/activate
    python -m pip install -r requirements.txt
    python evidencias/B5_preparar_analizar.py
    python evidencias/B6_generar_figuras.py
    python -I verificar.py datos/crudos/casos.csv
    python -I manifest.py evidencias

El control devuelve 1 por diseño con dos casos pendientes. Comprobar integridad: (cd evidencias && sha256sum -c MANIFEST.sha256). Comprobar crudos: sha256sum -c evidencias/B3_hashes_crudos.txt.

datos/crudos conserva copias byte a byte de las entradas disponibles; datos/procesados y evidencias contienen productos del análisis. El material LaTeX se encuentra en latex/. La reproducción analítica empieza en CSV exportados, no en la descarga histórica de 80 modelos. No se sustituyen los commits HF por un commit del repositorio de tesis. Licencia de publicación del trabajo de autor: pendiente; no se concede una licencia en nombre del estudiante. E1–E8 se presentan como correspondencia operativa al no haberse aportado la rúbrica extendida con los nombres oficiales de esos eslabones.

Para repetir la clonación de la instantánea local verificable:
    git clone instantanea_verificador.bundle ensayo
    cd ensayo
    python -I verificar.py evidencia/resultados.csv
