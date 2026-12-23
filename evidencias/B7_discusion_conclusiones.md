Discusión

La comparación de los ochenta modelos mostró que un único entorno podía servir a varias revisiones. Jiang et al. (2022) describen el ecosistema de artefactos preentrenados y los riesgos asociados con su distribución. En nuestro caso, la separación entre repositorio e instalación cambió concretamente el denominador del análisis. Los ochenta modelos describen el alcance de la exposición en la muestra, mientras que las cuarenta y una configuraciones constituyen las observaciones comparables. Contar cada modelo como una medición independiente daría peso adicional a las imágenes compartidas.

Lai et al. (2024) examinan vulnerabilidades presentes en sistemas de aprendizaje profundo. Nuestros resultados coinciden con la necesidad de identificar el componente instalado, pero la comparación agrega otra dimensión: dos procedimientos aplicados al mismo entorno recuperaron conjuntos distintos. El cotejo por rango redujo el número global de identificadores de cincuenta y ocho a cincuenta y seis. Esto importa porque un identificador exclusivo puede reflejar una contribución genuina o una asociación de versión discutible. Como señalan Ding et al. (2025) al estudiar la evaluación de detectores, la referencia que usa el análisis condiciona la interpretación de sus métricas.

La comparación antes y después aporta una prueba más específica que el recuento de alertas. En M03 se conservó la operación de configuración y desapareció la coincidencia objetivo bajo la misma base. En M01 la actualización quedó bloqueada por el intérprete y en M51 la atribución del componente permaneció abierta. Las estrategias de NIST (2024b) vinculan los controles con etapas de construcción y entrega. En este proyecto esa vinculación se concretó al impedir que un caso incompleto reciba el estado de cierre.

La interpretación conserva tres límites principales. La selección intencional impide generalizar la frecuencia a toda la plataforma. La unión de dos detectores omite los avisos que ambos pasan por alto. Las dependencias e imágenes base compartidas reducen la independencia efectiva entre entornos. Además, la prueba de configuración de M03 deja abierta la compatibilidad de la inferencia completa y el registro del trabajo de integración continua solo acredita la evaluación del archivo consolidado.

Conclusiones
1. Los modelos seleccionados quedaron asociados a entornos con avisos de seguridad relevantes.
2. La cobertura relativa favoreció a Grype y el cotejo por rango conservó la dirección del resultado.
3. La verificación de mitigación distinguió un cierre justificable de dos situaciones que requieren evidencia adicional.
4. La regla de integración tradujo la evidencia disponible en decisiones reproducibles por caso.

Trabajo futuro
1. Ampliar la muestra con réplicas temporales y agrupar explícitamente las imágenes de base.
2. Extender los casos antes/después a inferencia ordinaria y resolver la atribución y compatibilidad en los casos abiertos.
