Resumen

Se desarrolló un procedimiento para evaluar dependencias de modelos públicos de aprendizaje automático y verificar mitigaciones antes de su integración. Se seleccionaron intencionalmente 80 modelos de Hugging Face y se reconstruyeron 41 entornos. Dos herramientas compararon sus detecciones con la unión de avisos altos y críticos por entorno. Todos los entornos presentaron al menos un hallazgo. La cobertura media fue del 95,69 % para Grype y del 6,46 % para Dependency-Check. En uno de tres casos, la alerta desapareció después de actualizar la biblioteca y se conservó una operación funcional básica. Los otros dos quedaron pendientes por compatibilidad y atribución del componente. Un control de integración continua clasificó los casos según la evidencia disponible.

Palabras clave: aprendizaje automático, cadena de suministro, vulnerabilidades, dependencias, mitigación.

Abstract

We developed a procedure to assess dependencies of public machine learning models and verify mitigations before integration. A purposive sample of 80 Hugging Face models yielded 41 reconstructed environments. We compared the findings of two tools against the union of high and critical advisories in each environment. All environments had at least one finding. Mean relative coverage reached 95.69% for Grype and 6.46% for Dependency-Check. In one of three cases, the target alert disappeared after a library update and a basic functional operation succeeded. Compatibility and component attribution prevented closure of the remaining cases. A continuous integration check classified them according to the available evidence.

Keywords: machine learning, supply chain, vulnerabilities, dependencies, mitigation.
