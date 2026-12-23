0:00–0:50. Problema. Un repositorio de modelo y el software que utiliza son objetos distintos. La pregunta es qué versión instalada origina una alerta y qué evidencia permite cerrarla.
0:50–1:50. Método. Ochenta modelos compartieron cuarenta y un entornos. Syft inventarió componentes. Se comparó Grype sobre el inventario con Dependency-Check sobre dependencias, usando una fila por entorno.
1:50–3:00. Resultado. La diferencia media fue de 89,23 puntos porcentuales. Mostrar la primera figura y explicar el intervalo descriptivo de 84,21 a 93,84 puntos. La conclusión conserva su dirección al filtrar por rango.
3:00–4:10. Caso. En M03, actualizar Transformers de 4.30.2 a 4.38.0 eliminó la coincidencia y conservó una prueba de configuración. Los otros dos casos mostraron límites de compatibilidad y atribución.
4:10–5:00. Limitación y siguiente paso. La muestra es intencional y la unión no es una referencia exhaustiva. Probar inferencia real y ampliar el seguimiento por versión.

¿Por qué no 80 observaciones independientes? Porque varios modelos reutilizan exactamente el mismo inventario.
¿Un 100 % de cobertura implica detectar todo? Solo cubre la unión observada bajo la regla de selección.
¿Por qué el trabajo CI salió rojo? Existían dos casos pendientes y la regla devuelve código 1 en esa situación.
