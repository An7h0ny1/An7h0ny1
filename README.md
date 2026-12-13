### Anthony Parra | Backend Developer (Java / Spring Boot)

Ingeniero de Sistemas con experiencia práctica en desarrollo backend con Java y Spring Boot, enfocado en microservicios, APIs REST y entornos cloud. He diseñado e implementado arquitecturas y soluciones para los sectores fintech y salud, trabajando en equipos multiculturales bajo metodologías ágiles. Busco una posición como Ingeniero de Software Java para seguir creciendo en proyectos de escala.

**Tecnologías clave:** Java 21, Spring Boot 3.x, PostgreSQL, Resilience4j, Flyway, Docker, Git/GitHub.

---

#### 🛡️ Proyecto destacado: [Failsafe AI](https://github.com/An7h0ny1/Failsafe-AI-API)

Ecosistema de clasificación de tickets de soporte diseñado bajo patrones de resiliencia, seguridad semántica y observabilidad financiera en tiempo real.

- **Arquitectura defensiva y resiliencia (Resilience4j):** implementación de disyuntores en cascada (*Cascading Failover*). Si la línea principal (Groq / Llama 3.3) falla o se abre su Circuit Breaker, el flujo conmuta dinámicamente a Gemini; ante una caída total de red externa, el sistema degrada hacia un modelo de emergencia local (**AllMiniLM-L6-v2**) en la JVM.
- **Seguridad semántica local:** pipeline que previene la fuga de PII mediante un modelo **BERT NER** embebido vía **ONNX Runtime** y detecta *Prompt Injections* mediante similitud coseno antes de que los datos dejen la infraestructura local.
- **Persistencia y observabilidad:** migraciones controladas con **Flyway** sobre PostgreSQL, auditoría financiera asíncrona desacoplada mediante *Spring Application Events* (con políticas de reintento vía *Spring Retry*) y métricas expuestas en Prometheus.

---

#### ♟️ Chess Intelligence Platform (CIP)

[Chess Intelligence Platform](https://github.com/An7h0ny1/Chess_Intelligence_Platform) conecta el entrenamiento de repertorios de aperturas con el análisis de partidas reales. Importa PGN, detecta desviaciones del repertorio, evalúa su coste con Stockfish y convierte posiciones relevantes en ejercicios de repetición espaciada con FSRS-5.

**Explora la arquitectura generada desde el código fuente:**

![CIP architecture generated from source](assets/architecture/cip-architecture.svg)

El diagrama se genera mediante análisis estático de los paquetes e imports Java del repositorio. Las aristas representan declaraciones de importación entre paquetes; no representan llamadas en tiempo de ejecución.

- [Ver el grafo Mermaid](assets/architecture/cip-architecture.mmd)
- [Consultar el inventario JSON](assets/architecture/cip-architecture-inventory.json)

### Explorar la arquitectura

¿Quieres profundizar en cómo está construido CIP?

- [Consultar el generador de arquitectura (Python)](tools/architecture/generate_inventory.py)
- [Ver la automatización de GitHub Actions](.github/workflows/update-cip-architecture.yml)

---

Encuéntrame en [LinkedIn](https://linkedin.com/in/anthony-se).

