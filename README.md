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

<!-- CIP-3D-START -->

### CIP · 3D architecture

Generated from the Java package and static import inventory. Columns represent packages; column height represents Java file count; connecting beams represent static import dependencies. This is not a runtime call graph.

- **1. analysis** — 14 Java files
- **2. chess** — 12 Java files
- **3. identity** — 4 Java files
- **4. repertoire** — 25 Java files
- **5. root** — 1 Java files
- **6. shared** — 4 Java files
- **7. system** — 2 Java files
- **8. training** — 26 Java files

```stl
solid CIP_Architecture
  facet normal 0.00000 0.00000 -1.00000
    outer loop
      vertex -8.000 -64.000 0.000
      vertex -8.000 -48.000 0.000
      vertex 8.000 -48.000 0.000
    endloop
  endfacet
  facet normal 0.00000 0.00000 -1.00000
    outer loop
      vertex -8.000 -64.000 0.000
      vertex 8.000 -48.000 0.000
      vertex 8.000 -64.000 0.000
    endloop
  endfacet
  facet normal 0.00000 0.00000 1.00000
    outer loop
      vertex -8.000 -64.000 17.100
      vertex 8.000 -64.000 17.100
      vertex 8.000 -48.000 17.100
    endloop
  endfacet
  facet normal 0.00000 0.00000 1.00000
    outer loop
      vertex -8.000 -64.000 17.100
      vertex 8.000 -48.000 17.100
      vertex -8.000 -48.000 17.100
    endloop
  endfacet
  facet normal 0.00000 -1.00000 0.00000
    outer loop
      vertex -8.000 -64.000 0.000
      vertex 8.000 -64.000 0.000
      vertex 8.000 -64.000 17.100
    endloop
  endfacet
  facet normal 0.00000 -1.00000 0.00000
    outer loop
      vertex -8.000 -64.000 0.000
      vertex 8.000 -64.000 17.100
      vertex -8.000 -64.000 17.100
    endloop
  endfacet
  facet normal 1.00000 0.00000 0.00000
    outer loop
      vertex 8.000 -64.000 0.000
      vertex 8.000 -48.000 0.000
      vertex 8.000 -48.000 17.100
    endloop
  endfacet
  facet normal 1.00000 0.00000 0.00000
    outer loop
      vertex 8.000 -64.000 0.000
      vertex 8.000 -48.000 17.100
      vertex 8.000 -64.000 17.100
    endloop
  endfacet
  facet normal 0.00000 1.00000 0.00000
    outer loop
      vertex 8.000 -48.000 0.000
      vertex -8.000 -48.000 0.000
      vertex -8.000 -48.000 17.100
    endloop
  endfacet
  facet normal 0.00000 1.00000 -0.00000
    outer loop
      vertex 8.000 -48.000 0.000
      vertex -8.000 -48.000 17.100
      vertex 8.000 -48.000 17.100
    endloop
  endfacet
  facet normal -1.00000 0.00000 0.00000
    outer loop
      vertex -8.000 -48.000 0.000
      vertex -8.000 -64.000 0.000
      vertex -8.000 -64.000 17.100
    endloop
  endfacet
  facet normal -1.00000 0.00000 0.00000
    outer loop
      vertex -8.000 -48.000 0.000
      vertex -8.000 -64.000 17.100
      vertex -8.000 -48.000 17.100
    endloop
  endfacet
  facet normal 0.00000 0.00000 -1.00000
    outer loop
      vertex 31.598 -47.598 0.000
      vertex 31.598 -31.598 0.000
      vertex 47.598 -31.598 0.000
    endloop
  endfacet
  facet normal 0.00000 0.00000 -1.00000
    outer loop
      vertex 31.598 -47.598 0.000
      vertex 47.598 -31.598 0.000
      vertex 47.598 -47.598 0.000
    endloop
  endfacet
  facet normal 0.00000 0.00000 1.00000
    outer loop
      vertex 31.598 -47.598 15.800
      vertex 47.598 -47.598 15.800
      vertex 47.598 -31.598 15.800
    endloop
  endfacet
  facet normal 0.00000 0.00000 1.00000
    outer loop
      vertex 31.598 -47.598 15.800
      vertex 47.598 -31.598 15.800
      vertex 31.598 -31.598 15.800
    endloop
  endfacet
  facet normal 0.00000 -1.00000 0.00000
    outer loop
      vertex 31.598 -47.598 0.000
      vertex 47.598 -47.598 0.000
      vertex 47.598 -47.598 15.800
    endloop
  endfacet
  facet normal 0.00000 -1.00000 0.00000
    outer loop
      vertex 31.598 -47.598 0.000
      vertex 47.598 -47.598 15.800
      vertex 31.598 -47.598 15.800
    endloop
  endfacet
  facet normal 1.00000 0.00000 0.00000
    outer loop
      vertex 47.598 -47.598 0.000
      vertex 47.598 -31.598 0.000
      vertex 47.598 -31.598 15.800
    endloop
  endfacet
  facet normal 1.00000 0.00000 0.00000
    outer loop
      vertex 47.598 -47.598 0.000
      vertex 47.598 -31.598 15.800
      vertex 47.598 -47.598 15.800
    endloop
  endfacet
  facet normal 0.00000 1.00000 0.00000
    outer loop
      vertex 47.598 -31.598 0.000
      vertex 31.598 -31.598 0.000
      vertex 31.598 -31.598 15.800
    endloop
  endfacet
  facet normal 0.00000 1.00000 -0.00000
    outer loop
      vertex 47.598 -31.598 0.000
      vertex 31.598 -31.598 15.800
      vertex 47.598 -31.598 15.800
    endloop
  endfacet
  facet normal -1.00000 0.00000 0.00000
    outer loop
      vertex 31.598 -31.598 0.000
      vertex 31.598 -47.598 0.000
      vertex 31.598 -47.598 15.800
    endloop
  endfacet
  facet normal -1.00000 0.00000 0.00000
    outer loop
      vertex 31.598 -31.598 0.000
      vertex 31.598 -47.598 15.800
      vertex 31.598 -31.598 15.800
    endloop
  endfacet
  facet normal 0.00000 0.00000 -1.00000
    outer loop
      vertex 48.000 -8.000 0.000
      vertex 48.000 8.000 0.000
      vertex 64.000 8.000 0.000
    endloop
  endfacet
  facet normal 0.00000 0.00000 -1.00000
    outer loop
      vertex 48.000 -8.000 0.000
      vertex 64.000 8.000 0.000
      vertex 64.000 -8.000 0.000
    endloop
  endfacet
  facet normal 0.00000 0.00000 1.00000
    outer loop
      vertex 48.000 -8.000 10.600
      vertex 64.000 -8.000 10.600
      vertex 64.000 8.000 10.600
    endloop
  endfacet
  facet normal 0.00000 0.00000 1.00000
    outer loop
      vertex 48.000 -8.000 10.600
      vertex 64.000 8.000 10.600
      vertex 48.000 8.000 10.600
    endloop
  endfacet
  facet normal 0.00000 -1.00000 0.00000
    outer loop
      vertex 48.000 -8.000 0.000
      vertex 64.000 -8.000 0.000
      vertex 64.000 -8.000 10.600
    endloop
  endfacet
  facet normal 0.00000 -1.00000 0.00000
    outer loop
      vertex 48.000 -8.000 0.000
      vertex 64.000 -8.000 10.600
      vertex 48.000 -8.000 10.600
    endloop
  endfacet
  facet normal 1.00000 0.00000 0.00000
    outer loop
      vertex 64.000 -8.000 0.000
      vertex 64.000 8.000 0.000
      vertex 64.000 8.000 10.600
    endloop
  endfacet
  facet normal 1.00000 0.00000 0.00000
    outer loop
      vertex 64.000 -8.000 0.000
      vertex 64.000 8.000 10.600
      vertex 64.000 -8.000 10.600
    endloop
  endfacet
  facet normal 0.00000 1.00000 0.00000
    outer loop
      vertex 64.000 8.000 0.000
      vertex 48.000 8.000 0.000
      vertex 48.000 8.000 10.600
    endloop
  endfacet
  facet normal 0.00000 1.00000 -0.00000
    outer loop
      vertex 64.000 8.000 0.000
      vertex 48.000 8.000 10.600
      vertex 64.000 8.000 10.600
    endloop
  endfacet
  facet normal -1.00000 0.00000 0.00000
    outer loop
      vertex 48.000 8.000 0.000
      vertex 48.000 -8.000 0.000
      vertex 48.000 -8.000 10.600
    endloop
  endfacet
  facet normal -1.00000 0.00000 0.00000
    outer loop
      vertex 48.000 8.000 0.000
      vertex 48.000 -8.000 10.600
      vertex 48.000 8.000 10.600
    endloop
  endfacet
  facet normal 0.00000 0.00000 -1.00000
    outer loop
      vertex 31.598 31.598 0.000
      vertex 31.598 47.598 0.000
      vertex 47.598 47.598 0.000
    endloop
  endfacet
  facet normal 0.00000 0.00000 -1.00000
    outer loop
      vertex 31.598 31.598 0.000
      vertex 47.598 47.598 0.000
      vertex 47.598 31.598 0.000
    endloop
  endfacet
  facet normal 0.00000 0.00000 1.00000
    outer loop
      vertex 31.598 31.598 24.250
      vertex 47.598 31.598 24.250
      vertex 47.598 47.598 24.250
    endloop
  endfacet
  facet normal 0.00000 0.00000 1.00000
    outer loop
      vertex 31.598 31.598 24.250
      vertex 47.598 47.598 24.250
      vertex 31.598 47.598 24.250
    endloop
  endfacet
  facet normal 0.00000 -1.00000 0.00000
    outer loop
      vertex 31.598 31.598 0.000
      vertex 47.598 31.598 0.000
      vertex 47.598 31.598 24.250
    endloop
  endfacet
  facet normal 0.00000 -1.00000 0.00000
    outer loop
      vertex 31.598 31.598 0.000
      vertex 47.598 31.598 24.250
      vertex 31.598 31.598 24.250
    endloop
  endfacet
  facet normal 1.00000 0.00000 0.00000
    outer loop
      vertex 47.598 31.598 0.000
      vertex 47.598 47.598 0.000
      vertex 47.598 47.598 24.250
    endloop
  endfacet
  facet normal 1.00000 0.00000 0.00000
    outer loop
      vertex 47.598 31.598 0.000
      vertex 47.598 47.598 24.250
      vertex 47.598 31.598 24.250
    endloop
  endfacet
  facet normal 0.00000 1.00000 0.00000
    outer loop
      vertex 47.598 47.598 0.000
      vertex 31.598 47.598 0.000
      vertex 31.598 47.598 24.250
    endloop
  endfacet
  facet normal 0.00000 1.00000 -0.00000
    outer loop
      vertex 47.598 47.598 0.000
      vertex 31.598 47.598 24.250
      vertex 47.598 47.598 24.250
    endloop
  endfacet
  facet normal -1.00000 0.00000 0.00000
    outer loop
      vertex 31.598 47.598 0.000
      vertex 31.598 31.598 0.000
      vertex 31.598 31.598 24.250
    endloop
  endfacet
  facet normal -1.00000 0.00000 0.00000
    outer loop
      vertex 31.598 47.598 0.000
      vertex 31.598 31.598 24.250
      vertex 31.598 47.598 24.250
    endloop
  endfacet
  facet normal 0.00000 0.00000 -1.00000
    outer loop
      vertex -8.000 48.000 0.000
      vertex -8.000 64.000 0.000
      vertex 8.000 64.000 0.000
    endloop
  endfacet
  facet normal 0.00000 0.00000 -1.00000
    outer loop
      vertex -8.000 48.000 0.000
      vertex 8.000 64.000 0.000
      vertex 8.000 48.000 0.000
    endloop
  endfacet
  facet normal 0.00000 0.00000 1.00000
    outer loop
      vertex -8.000 48.000 8.650
      vertex 8.000 48.000 8.650
      vertex 8.000 64.000 8.650
    endloop
  endfacet
  facet normal 0.00000 0.00000 1.00000
    outer loop
      vertex -8.000 48.000 8.650
      vertex 8.000 64.000 8.650
      vertex -8.000 64.000 8.650
    endloop
  endfacet
  facet normal 0.00000 -1.00000 0.00000
    outer loop
      vertex -8.000 48.000 0.000
      vertex 8.000 48.000 0.000
      vertex 8.000 48.000 8.650
    endloop
  endfacet
  facet normal 0.00000 -1.00000 0.00000
    outer loop
      vertex -8.000 48.000 0.000
      vertex 8.000 48.000 8.650
      vertex -8.000 48.000 8.650
    endloop
  endfacet
  facet normal 1.00000 0.00000 0.00000
    outer loop
      vertex 8.000 48.000 0.000
      vertex 8.000 64.000 0.000
      vertex 8.000 64.000 8.650
    endloop
  endfacet
  facet normal 1.00000 0.00000 0.00000
    outer loop
      vertex 8.000 48.000 0.000
      vertex 8.000 64.000 8.650
      vertex 8.000 48.000 8.650
    endloop
  endfacet
  facet normal 0.00000 1.00000 0.00000
    outer loop
      vertex 8.000 64.000 0.000
      vertex -8.000 64.000 0.000
      vertex -8.000 64.000 8.650
    endloop
  endfacet
  facet normal 0.00000 1.00000 -0.00000
    outer loop
      vertex 8.000 64.000 0.000
      vertex -8.000 64.000 8.650
      vertex 8.000 64.000 8.650
    endloop
  endfacet
  facet normal -1.00000 0.00000 0.00000
    outer loop
      vertex -8.000 64.000 0.000
      vertex -8.000 48.000 0.000
      vertex -8.000 48.000 8.650
    endloop
  endfacet
  facet normal -1.00000 0.00000 0.00000
    outer loop
      vertex -8.000 64.000 0.000
      vertex -8.000 48.000 8.650
      vertex -8.000 64.000 8.650
    endloop
  endfacet
  facet normal 0.00000 0.00000 -1.00000
    outer loop
      vertex -47.598 31.598 0.000
      vertex -47.598 47.598 0.000
      vertex -31.598 47.598 0.000
    endloop
  endfacet
  facet normal 0.00000 0.00000 -1.00000
    outer loop
      vertex -47.598 31.598 0.000
      vertex -31.598 47.598 0.000
      vertex -31.598 31.598 0.000
    endloop
  endfacet
  facet normal 0.00000 0.00000 1.00000
    outer loop
      vertex -47.598 31.598 10.600
      vertex -31.598 31.598 10.600
      vertex -31.598 47.598 10.600
    endloop
  endfacet
  facet normal 0.00000 0.00000 1.00000
    outer loop
      vertex -47.598 31.598 10.600
      vertex -31.598 47.598 10.600
      vertex -47.598 47.598 10.600
    endloop
  endfacet
  facet normal 0.00000 -1.00000 0.00000
    outer loop
      vertex -47.598 31.598 0.000
      vertex -31.598 31.598 0.000
      vertex -31.598 31.598 10.600
    endloop
  endfacet
  facet normal 0.00000 -1.00000 0.00000
    outer loop
      vertex -47.598 31.598 0.000
      vertex -31.598 31.598 10.600
      vertex -47.598 31.598 10.600
    endloop
  endfacet
  facet normal 1.00000 0.00000 0.00000
    outer loop
      vertex -31.598 31.598 0.000
      vertex -31.598 47.598 0.000
      vertex -31.598 47.598 10.600
    endloop
  endfacet
  facet normal 1.00000 0.00000 0.00000
    outer loop
      vertex -31.598 31.598 0.000
      vertex -31.598 47.598 10.600
      vertex -31.598 31.598 10.600
    endloop
  endfacet
  facet normal 0.00000 1.00000 0.00000
    outer loop
      vertex -31.598 47.598 0.000
      vertex -47.598 47.598 0.000
      vertex -47.598 47.598 10.600
    endloop
  endfacet
  facet normal 0.00000 1.00000 -0.00000
    outer loop
      vertex -31.598 47.598 0.000
      vertex -47.598 47.598 10.600
      vertex -31.598 47.598 10.600
    endloop
  endfacet
  facet normal -1.00000 0.00000 0.00000
    outer loop
      vertex -47.598 47.598 0.000
      vertex -47.598 31.598 0.000
      vertex -47.598 31.598 10.600
    endloop
  endfacet
  facet normal -1.00000 0.00000 0.00000
    outer loop
      vertex -47.598 47.598 0.000
      vertex -47.598 31.598 10.600
      vertex -47.598 47.598 10.600
    endloop
  endfacet
  facet normal 0.00000 0.00000 -1.00000
    outer loop
      vertex -64.000 -8.000 0.000
      vertex -64.000 8.000 0.000
      vertex -48.000 8.000 0.000
    endloop
  endfacet
  facet normal 0.00000 0.00000 -1.00000
    outer loop
      vertex -64.000 -8.000 0.000
      vertex -48.000 8.000 0.000
      vertex -48.000 -8.000 0.000
    endloop
  endfacet
  facet normal 0.00000 0.00000 1.00000
    outer loop
      vertex -64.000 -8.000 9.300
      vertex -48.000 -8.000 9.300
      vertex -48.000 8.000 9.300
    endloop
  endfacet
  facet normal 0.00000 0.00000 1.00000
    outer loop
      vertex -64.000 -8.000 9.300
      vertex -48.000 8.000 9.300
      vertex -64.000 8.000 9.300
    endloop
  endfacet
  facet normal 0.00000 -1.00000 0.00000
    outer loop
      vertex -64.000 -8.000 0.000
      vertex -48.000 -8.000 0.000
      vertex -48.000 -8.000 9.300
    endloop
  endfacet
  facet normal 0.00000 -1.00000 0.00000
    outer loop
      vertex -64.000 -8.000 0.000
      vertex -48.000 -8.000 9.300
      vertex -64.000 -8.000 9.300
    endloop
  endfacet
  facet normal 1.00000 0.00000 0.00000
    outer loop
      vertex -48.000 -8.000 0.000
      vertex -48.000 8.000 0.000
      vertex -48.000 8.000 9.300
    endloop
  endfacet
  facet normal 1.00000 0.00000 0.00000
    outer loop
      vertex -48.000 -8.000 0.000
      vertex -48.000 8.000 9.300
      vertex -48.000 -8.000 9.300
    endloop
  endfacet
  facet normal 0.00000 1.00000 0.00000
    outer loop
      vertex -48.000 8.000 0.000
      vertex -64.000 8.000 0.000
      vertex -64.000 8.000 9.300
    endloop
  endfacet
  facet normal 0.00000 1.00000 -0.00000
    outer loop
      vertex -48.000 8.000 0.000
      vertex -64.000 8.000 9.300
      vertex -48.000 8.000 9.300
    endloop
  endfacet
  facet normal -1.00000 0.00000 0.00000
    outer loop
      vertex -64.000 8.000 0.000
      vertex -64.000 -8.000 0.000
      vertex -64.000 -8.000 9.300
    endloop
  endfacet
  facet normal -1.00000 0.00000 0.00000
    outer loop
      vertex -64.000 8.000 0.000
      vertex -64.000 -8.000 9.300
      vertex -64.000 8.000 9.300
    endloop
  endfacet
  facet normal 0.00000 0.00000 -1.00000
    outer loop
      vertex -47.598 -47.598 0.000
      vertex -47.598 -31.598 0.000
      vertex -31.598 -31.598 0.000
    endloop
  endfacet
  facet normal 0.00000 0.00000 -1.00000
    outer loop
      vertex -47.598 -47.598 0.000
      vertex -31.598 -31.598 0.000
      vertex -31.598 -47.598 0.000
    endloop
  endfacet
  facet normal 0.00000 0.00000 1.00000
    outer loop
      vertex -47.598 -47.598 24.900
      vertex -31.598 -47.598 24.900
      vertex -31.598 -31.598 24.900
    endloop
  endfacet
  facet normal 0.00000 0.00000 1.00000
    outer loop
      vertex -47.598 -47.598 24.900
      vertex -31.598 -31.598 24.900
      vertex -47.598 -31.598 24.900
    endloop
  endfacet
  facet normal 0.00000 -1.00000 0.00000
    outer loop
      vertex -47.598 -47.598 0.000
      vertex -31.598 -47.598 0.000
      vertex -31.598 -47.598 24.900
    endloop
  endfacet
  facet normal 0.00000 -1.00000 0.00000
    outer loop
      vertex -47.598 -47.598 0.000
      vertex -31.598 -47.598 24.900
      vertex -47.598 -47.598 24.900
    endloop
  endfacet
  facet normal 1.00000 0.00000 0.00000
    outer loop
      vertex -31.598 -47.598 0.000
      vertex -31.598 -31.598 0.000
      vertex -31.598 -31.598 24.900
    endloop
  endfacet
  facet normal 1.00000 0.00000 0.00000
    outer loop
      vertex -31.598 -47.598 0.000
      vertex -31.598 -31.598 24.900
      vertex -31.598 -47.598 24.900
    endloop
  endfacet
  facet normal 0.00000 1.00000 0.00000
    outer loop
      vertex -31.598 -31.598 0.000
      vertex -47.598 -31.598 0.000
      vertex -47.598 -31.598 24.900
    endloop
  endfacet
  facet normal 0.00000 1.00000 -0.00000
    outer loop
      vertex -31.598 -31.598 0.000
      vertex -47.598 -31.598 24.900
      vertex -31.598 -31.598 24.900
    endloop
  endfacet
  facet normal -1.00000 0.00000 0.00000
    outer loop
      vertex -47.598 -31.598 0.000
      vertex -47.598 -47.598 0.000
      vertex -47.598 -47.598 24.900
    endloop
  endfacet
  facet normal -1.00000 0.00000 0.00000
    outer loop
      vertex -47.598 -31.598 0.000
      vertex -47.598 -47.598 24.900
      vertex -47.598 -31.598 24.900
    endloop
  endfacet
  facet normal -0.00000 0.00000 1.00000
    outer loop
      vertex 7.732 -52.040 1.500
      vertex 8.268 -53.333 1.500
      vertex 31.866 -43.558 1.500
    endloop
  endfacet
  facet normal 0.00000 0.00000 1.00000
    outer loop
      vertex 7.732 -52.040 1.500
      vertex 31.866 -43.558 1.500
      vertex 31.330 -42.265 1.500
    endloop
  endfacet
  facet normal 0.00000 0.00000 -1.00000
    outer loop
      vertex 7.732 -52.040 2.800
      vertex 31.330 -42.265 2.800
      vertex 31.866 -43.558 2.800
    endloop
  endfacet
  facet normal 0.00000 0.00000 -1.00000
    outer loop
      vertex 7.732 -52.040 2.800
      vertex 31.866 -43.558 2.800
      vertex 8.268 -53.333 2.800
    endloop
  endfacet
  facet normal 0.38268 -0.92388 0.00000
    outer loop
      vertex 7.732 -52.040 1.500
      vertex 31.330 -42.265 1.500
      vertex 31.330 -42.265 2.800
    endloop
  endfacet
  facet normal 0.38268 -0.92388 0.00000
    outer loop
      vertex 7.732 -52.040 1.500
      vertex 31.330 -42.265 2.800
      vertex 7.732 -52.040 2.800
    endloop
  endfacet
  facet normal -0.92388 -0.38268 0.00000
    outer loop
      vertex 31.330 -42.265 1.500
      vertex 31.866 -43.558 1.500
      vertex 31.866 -43.558 2.800
    endloop
  endfacet
  facet normal -0.92388 -0.38268 0.00000
    outer loop
      vertex 31.330 -42.265 1.500
      vertex 31.866 -43.558 2.800
      vertex 31.330 -42.265 2.800
    endloop
  endfacet
  facet normal -0.38268 0.92388 0.00000
    outer loop
      vertex 31.866 -43.558 1.500
      vertex 8.268 -53.333 1.500
      vertex 8.268 -53.333 2.800
    endloop
  endfacet
  facet normal -0.38268 0.92388 0.00000
    outer loop
      vertex 31.866 -43.558 1.500
      vertex 8.268 -53.333 2.800
      vertex 31.866 -43.558 2.800
    endloop
  endfacet
  facet normal 0.92388 0.38268 0.00000
    outer loop
      vertex 8.268 -53.333 1.500
      vertex 7.732 -52.040 1.500
      vertex 7.732 -52.040 2.800
    endloop
  endfacet
  facet normal 0.92388 0.38268 -0.00000
    outer loop
      vertex 8.268 -53.333 1.500
      vertex 7.732 -52.040 2.800
      vertex 8.268 -53.333 2.800
    endloop
  endfacet
  facet normal -0.00000 0.00000 1.00000
    outer loop
      vertex 7.505 -47.505 1.500
      vertex 8.495 -48.495 1.500
      vertex 48.495 -8.495 1.500
    endloop
  endfacet
  facet normal 0.00000 0.00000 1.00000
    outer loop
      vertex 7.505 -47.505 1.500
      vertex 48.495 -8.495 1.500
      vertex 47.505 -7.505 1.500
    endloop
  endfacet
  facet normal 0.00000 0.00000 -1.00000
    outer loop
      vertex 7.505 -47.505 2.800
      vertex 47.505 -7.505 2.800
      vertex 48.495 -8.495 2.800
    endloop
  endfacet
  facet normal 0.00000 0.00000 -1.00000
    outer loop
      vertex 7.505 -47.505 2.800
      vertex 48.495 -8.495 2.800
      vertex 8.495 -48.495 2.800
    endloop
  endfacet
  facet normal 0.70711 -0.70711 0.00000
    outer loop
      vertex 7.505 -47.505 1.500
      vertex 47.505 -7.505 1.500
      vertex 47.505 -7.505 2.800
    endloop
  endfacet
  facet normal 0.70711 -0.70711 0.00000
    outer loop
      vertex 7.505 -47.505 1.500
      vertex 47.505 -7.505 2.800
      vertex 7.505 -47.505 2.800
    endloop
  endfacet
  facet normal -0.70711 -0.70711 0.00000
    outer loop
      vertex 47.505 -7.505 1.500
      vertex 48.495 -8.495 1.500
      vertex 48.495 -8.495 2.800
    endloop
  endfacet
  facet normal -0.70711 -0.70711 0.00000
    outer loop
      vertex 47.505 -7.505 1.500
      vertex 48.495 -8.495 2.800
      vertex 47.505 -7.505 2.800
    endloop
  endfacet
  facet normal -0.70711 0.70711 0.00000
    outer loop
      vertex 48.495 -8.495 1.500
      vertex 8.495 -48.495 1.500
      vertex 8.495 -48.495 2.800
    endloop
  endfacet
  facet normal -0.70711 0.70711 0.00000
    outer loop
      vertex 48.495 -8.495 1.500
      vertex 8.495 -48.495 2.800
      vertex 48.495 -8.495 2.800
    endloop
  endfacet
  facet normal 0.70711 0.70711 0.00000
    outer loop
      vertex 8.495 -48.495 1.500
      vertex 7.505 -47.505 1.500
      vertex 7.505 -47.505 2.800
    endloop
  endfacet
  facet normal 0.70711 0.70711 -0.00000
    outer loop
      vertex 8.495 -48.495 1.500
      vertex 7.505 -47.505 2.800
      vertex 8.495 -48.495 2.800
    endloop
  endfacet
  facet normal -0.00000 0.00000 1.00000
    outer loop
      vertex 2.667 -47.732 1.500
      vertex 3.960 -48.268 1.500
      vertex 36.931 31.330 1.500
    endloop
  endfacet
  facet normal 0.00000 0.00000 1.00000
    outer loop
      vertex 2.667 -47.732 1.500
      vertex 36.931 31.330 1.500
      vertex 35.638 31.866 1.500
    endloop
  endfacet
  facet normal 0.00000 0.00000 -1.00000
    outer loop
      vertex 2.667 -47.732 2.800
      vertex 35.638 31.866 2.800
      vertex 36.931 31.330 2.800
    endloop
  endfacet
  facet normal 0.00000 0.00000 -1.00000
    outer loop
      vertex 2.667 -47.732 2.800
      vertex 36.931 31.330 2.800
      vertex 3.960 -48.268 2.800
    endloop
  endfacet
  facet normal 0.92388 -0.38268 0.00000
    outer loop
      vertex 2.667 -47.732 1.500
      vertex 35.638 31.866 1.500
      vertex 35.638 31.866 2.800
    endloop
  endfacet
  facet normal 0.92388 -0.38268 0.00000
    outer loop
      vertex 2.667 -47.732 1.500
      vertex 35.638 31.866 2.800
      vertex 2.667 -47.732 2.800
    endloop
  endfacet
  facet normal -0.38268 -0.92388 0.00000
    outer loop
      vertex 35.638 31.866 1.500
      vertex 36.931 31.330 1.500
      vertex 36.931 31.330 2.800
    endloop
  endfacet
  facet normal -0.38268 -0.92388 0.00000
    outer loop
      vertex 35.638 31.866 1.500
      vertex 36.931 31.330 2.800
      vertex 35.638 31.866 2.800
    endloop
  endfacet
  facet normal -0.92388 0.38268 0.00000
    outer loop
      vertex 36.931 31.330 1.500
      vertex 3.960 -48.268 1.500
      vertex 3.960 -48.268 2.800
    endloop
  endfacet
  facet normal -0.92388 0.38268 0.00000
    outer loop
      vertex 36.931 31.330 1.500
      vertex 3.960 -48.268 2.800
      vertex 36.931 31.330 2.800
    endloop
  endfacet
  facet normal 0.38268 0.92388 0.00000
    outer loop
      vertex 3.960 -48.268 1.500
      vertex 2.667 -47.732 1.500
      vertex 2.667 -47.732 2.800
    endloop
  endfacet
  facet normal 0.38268 0.92388 -0.00000
    outer loop
      vertex 3.960 -48.268 1.500
      vertex 2.667 -47.732 2.800
      vertex 3.960 -48.268 2.800
    endloop
  endfacet
  facet normal 0.00000 -0.00000 1.00000
    outer loop
      vertex -3.960 -48.268 1.500
      vertex -2.667 -47.732 1.500
      vertex -35.638 31.866 1.500
    endloop
  endfacet
  facet normal 0.00000 0.00000 1.00000
    outer loop
      vertex -3.960 -48.268 1.500
      vertex -35.638 31.866 1.500
      vertex -36.931 31.330 1.500
    endloop
  endfacet
  facet normal 0.00000 0.00000 -1.00000
    outer loop
      vertex -3.960 -48.268 2.800
      vertex -36.931 31.330 2.800
      vertex -35.638 31.866 2.800
    endloop
  endfacet
  facet normal 0.00000 0.00000 -1.00000
    outer loop
      vertex -3.960 -48.268 2.800
      vertex -35.638 31.866 2.800
      vertex -2.667 -47.732 2.800
    endloop
  endfacet
  facet normal 0.92388 0.38268 0.00000
    outer loop
      vertex -3.960 -48.268 1.500
      vertex -36.931 31.330 1.500
      vertex -36.931 31.330 2.800
    endloop
  endfacet
  facet normal 0.92388 0.38268 -0.00000
    outer loop
      vertex -3.960 -48.268 1.500
      vertex -36.931 31.330 2.800
      vertex -3.960 -48.268 2.800
    endloop
  endfacet
  facet normal 0.38268 -0.92388 0.00000
    outer loop
      vertex -36.931 31.330 1.500
      vertex -35.638 31.866 1.500
      vertex -35.638 31.866 2.800
    endloop
  endfacet
  facet normal 0.38268 -0.92388 0.00000
    outer loop
      vertex -36.931 31.330 1.500
      vertex -35.638 31.866 2.800
      vertex -36.931 31.330 2.800
    endloop
  endfacet
  facet normal -0.92388 -0.38268 0.00000
    outer loop
      vertex -35.638 31.866 1.500
      vertex -2.667 -47.732 1.500
      vertex -2.667 -47.732 2.800
    endloop
  endfacet
  facet normal -0.92388 -0.38268 0.00000
    outer loop
      vertex -35.638 31.866 1.500
      vertex -2.667 -47.732 2.800
      vertex -35.638 31.866 2.800
    endloop
  endfacet
  facet normal -0.38268 0.92388 0.00000
    outer loop
      vertex -2.667 -47.732 1.500
      vertex -3.960 -48.268 1.500
      vertex -3.960 -48.268 2.800
    endloop
  endfacet
  facet normal -0.38268 0.92388 0.00000
    outer loop
      vertex -2.667 -47.732 1.500
      vertex -3.960 -48.268 2.800
      vertex -2.667 -47.732 2.800
    endloop
  endfacet
  facet normal 0.00000 -0.00000 1.00000
    outer loop
      vertex -8.268 -53.333 1.500
      vertex -7.732 -52.040 1.500
      vertex -31.330 -42.265 1.500
    endloop
  endfacet
  facet normal 0.00000 0.00000 1.00000
    outer loop
      vertex -8.268 -53.333 1.500
      vertex -31.330 -42.265 1.500
      vertex -31.866 -43.558 1.500
    endloop
  endfacet
  facet normal 0.00000 0.00000 -1.00000
    outer loop
      vertex -8.268 -53.333 2.800
      vertex -31.866 -43.558 2.800
      vertex -31.330 -42.265 2.800
    endloop
  endfacet
  facet normal 0.00000 0.00000 -1.00000
    outer loop
      vertex -8.268 -53.333 2.800
      vertex -31.330 -42.265 2.800
      vertex -7.732 -52.040 2.800
    endloop
  endfacet
  facet normal 0.38268 0.92388 0.00000
    outer loop
      vertex -8.268 -53.333 1.500
      vertex -31.866 -43.558 1.500
      vertex -31.866 -43.558 2.800
    endloop
  endfacet
  facet normal 0.38268 0.92388 -0.00000
    outer loop
      vertex -8.268 -53.333 1.500
      vertex -31.866 -43.558 2.800
      vertex -8.268 -53.333 2.800
    endloop
  endfacet
  facet normal 0.92388 -0.38268 0.00000
    outer loop
      vertex -31.866 -43.558 1.500
      vertex -31.330 -42.265 1.500
      vertex -31.330 -42.265 2.800
    endloop
  endfacet
  facet normal 0.92388 -0.38268 0.00000
    outer loop
      vertex -31.866 -43.558 1.500
      vertex -31.330 -42.265 2.800
      vertex -31.866 -43.558 2.800
    endloop
  endfacet
  facet normal -0.38268 -0.92388 0.00000
    outer loop
      vertex -31.330 -42.265 1.500
      vertex -7.732 -52.040 1.500
      vertex -7.732 -52.040 2.800
    endloop
  endfacet
  facet normal -0.38268 -0.92388 0.00000
    outer loop
      vertex -31.330 -42.265 1.500
      vertex -7.732 -52.040 2.800
      vertex -31.330 -42.265 2.800
    endloop
  endfacet
  facet normal -0.92388 0.38268 0.00000
    outer loop
      vertex -7.732 -52.040 1.500
      vertex -8.268 -53.333 1.500
      vertex -8.268 -53.333 2.800
    endloop
  endfacet
  facet normal -0.92388 0.38268 0.00000
    outer loop
      vertex -7.732 -52.040 1.500
      vertex -8.268 -53.333 2.800
      vertex -7.732 -52.040 2.800
    endloop
  endfacet
  facet normal 0.00000 0.00000 1.00000
    outer loop
      vertex 40.298 31.598 1.500
      vertex 38.898 31.598 1.500
      vertex 38.898 -31.598 1.500
    endloop
  endfacet
  facet normal 0.00000 0.00000 1.00000
    outer loop
      vertex 40.298 31.598 1.500
      vertex 38.898 -31.598 1.500
      vertex 40.298 -31.598 1.500
    endloop
  endfacet
  facet normal 0.00000 -0.00000 -1.00000
    outer loop
      vertex 40.298 31.598 2.800
      vertex 40.298 -31.598 2.800
      vertex 38.898 -31.598 2.800
    endloop
  endfacet
  facet normal -0.00000 0.00000 -1.00000
    outer loop
      vertex 40.298 31.598 2.800
      vertex 38.898 -31.598 2.800
      vertex 38.898 31.598 2.800
    endloop
  endfacet
  facet normal -1.00000 0.00000 0.00000
    outer loop
      vertex 40.298 31.598 1.500
      vertex 40.298 -31.598 1.500
      vertex 40.298 -31.598 2.800
    endloop
  endfacet
  facet normal -1.00000 0.00000 0.00000
    outer loop
      vertex 40.298 31.598 1.500
      vertex 40.298 -31.598 2.800
      vertex 40.298 31.598 2.800
    endloop
  endfacet
  facet normal 0.00000 1.00000 0.00000
    outer loop
      vertex 40.298 -31.598 1.500
      vertex 38.898 -31.598 1.500
      vertex 38.898 -31.598 2.800
    endloop
  endfacet
  facet normal 0.00000 1.00000 -0.00000
    outer loop
      vertex 40.298 -31.598 1.500
      vertex 38.898 -31.598 2.800
      vertex 40.298 -31.598 2.800
    endloop
  endfacet
  facet normal 1.00000 0.00000 0.00000
    outer loop
      vertex 38.898 -31.598 1.500
      vertex 38.898 31.598 1.500
      vertex 38.898 31.598 2.800
    endloop
  endfacet
  facet normal 1.00000 0.00000 0.00000
    outer loop
      vertex 38.898 -31.598 1.500
      vertex 38.898 31.598 2.800
      vertex 38.898 -31.598 2.800
    endloop
  endfacet
  facet normal 0.00000 -1.00000 0.00000
    outer loop
      vertex 38.898 31.598 1.500
      vertex 40.298 31.598 1.500
      vertex 40.298 31.598 2.800
    endloop
  endfacet
  facet normal 0.00000 -1.00000 0.00000
    outer loop
      vertex 38.898 31.598 1.500
      vertex 40.298 31.598 2.800
      vertex 38.898 31.598 2.800
    endloop
  endfacet
  facet normal 0.00000 0.00000 1.00000
    outer loop
      vertex 43.558 31.866 1.500
      vertex 42.265 31.330 1.500
      vertex 52.040 7.732 1.500
    endloop
  endfacet
  facet normal 0.00000 0.00000 1.00000
    outer loop
      vertex 43.558 31.866 1.500
      vertex 52.040 7.732 1.500
      vertex 53.333 8.268 1.500
    endloop
  endfacet
  facet normal 0.00000 0.00000 -1.00000
    outer loop
      vertex 43.558 31.866 2.800
      vertex 53.333 8.268 2.800
      vertex 52.040 7.732 2.800
    endloop
  endfacet
  facet normal 0.00000 -0.00000 -1.00000
    outer loop
      vertex 43.558 31.866 2.800
      vertex 52.040 7.732 2.800
      vertex 42.265 31.330 2.800
    endloop
  endfacet
  facet normal -0.92388 -0.38268 0.00000
    outer loop
      vertex 43.558 31.866 1.500
      vertex 53.333 8.268 1.500
      vertex 53.333 8.268 2.800
    endloop
  endfacet
  facet normal -0.92388 -0.38268 0.00000
    outer loop
      vertex 43.558 31.866 1.500
      vertex 53.333 8.268 2.800
      vertex 43.558 31.866 2.800
    endloop
  endfacet
  facet normal -0.38268 0.92388 0.00000
    outer loop
      vertex 53.333 8.268 1.500
      vertex 52.040 7.732 1.500
      vertex 52.040 7.732 2.800
    endloop
  endfacet
  facet normal -0.38268 0.92388 0.00000
    outer loop
      vertex 53.333 8.268 1.500
      vertex 52.040 7.732 2.800
      vertex 53.333 8.268 2.800
    endloop
  endfacet
  facet normal 0.92388 0.38268 0.00000
    outer loop
      vertex 52.040 7.732 1.500
      vertex 42.265 31.330 1.500
      vertex 42.265 31.330 2.800
    endloop
  endfacet
  facet normal 0.92388 0.38268 -0.00000
    outer loop
      vertex 52.040 7.732 1.500
      vertex 42.265 31.330 2.800
      vertex 52.040 7.732 2.800
    endloop
  endfacet
  facet normal 0.38268 -0.92388 0.00000
    outer loop
      vertex 42.265 31.330 1.500
      vertex 43.558 31.866 1.500
      vertex 43.558 31.866 2.800
    endloop
  endfacet
  facet normal 0.38268 -0.92388 0.00000
    outer loop
      vertex 42.265 31.330 1.500
      vertex 43.558 31.866 2.800
      vertex 42.265 31.330 2.800
    endloop
  endfacet
  facet normal 0.00000 -0.00000 1.00000
    outer loop
      vertex 31.598 38.898 1.500
      vertex 31.598 40.298 1.500
      vertex -31.598 40.298 1.500
    endloop
  endfacet
  facet normal 0.00000 0.00000 1.00000
    outer loop
      vertex 31.598 38.898 1.500
      vertex -31.598 40.298 1.500
      vertex -31.598 38.898 1.500
    endloop
  endfacet
  facet normal 0.00000 0.00000 -1.00000
    outer loop
      vertex 31.598 38.898 2.800
      vertex -31.598 38.898 2.800
      vertex -31.598 40.298 2.800
    endloop
  endfacet
  facet normal 0.00000 0.00000 -1.00000
    outer loop
      vertex 31.598 38.898 2.800
      vertex -31.598 40.298 2.800
      vertex 31.598 40.298 2.800
    endloop
  endfacet
  facet normal 0.00000 1.00000 0.00000
    outer loop
      vertex 31.598 38.898 1.500
      vertex -31.598 38.898 1.500
      vertex -31.598 38.898 2.800
    endloop
  endfacet
  facet normal 0.00000 1.00000 -0.00000
    outer loop
      vertex 31.598 38.898 1.500
      vertex -31.598 38.898 2.800
      vertex 31.598 38.898 2.800
    endloop
  endfacet
  facet normal 1.00000 0.00000 0.00000
    outer loop
      vertex -31.598 38.898 1.500
      vertex -31.598 40.298 1.500
      vertex -31.598 40.298 2.800
    endloop
  endfacet
  facet normal 1.00000 0.00000 0.00000
    outer loop
      vertex -31.598 38.898 1.500
      vertex -31.598 40.298 2.800
      vertex -31.598 38.898 2.800
    endloop
  endfacet
  facet normal -0.00000 -1.00000 0.00000
    outer loop
      vertex -31.598 40.298 1.500
      vertex 31.598 40.298 1.500
      vertex 31.598 40.298 2.800
    endloop
  endfacet
  facet normal -0.00000 -1.00000 0.00000
    outer loop
      vertex -31.598 40.298 1.500
      vertex 31.598 40.298 2.800
      vertex -31.598 40.298 2.800
    endloop
  endfacet
  facet normal -1.00000 0.00000 0.00000
    outer loop
      vertex 31.598 40.298 1.500
      vertex 31.598 38.898 1.500
      vertex 31.598 38.898 2.800
    endloop
  endfacet
  facet normal -1.00000 0.00000 0.00000
    outer loop
      vertex 31.598 40.298 1.500
      vertex 31.598 38.898 2.800
      vertex 31.598 40.298 2.800
    endloop
  endfacet
  facet normal 0.00000 0.00000 1.00000
    outer loop
      vertex 32.093 31.103 1.500
      vertex 31.103 32.093 1.500
      vertex -32.093 -31.103 1.500
    endloop
  endfacet
  facet normal 0.00000 0.00000 1.00000
    outer loop
      vertex 32.093 31.103 1.500
      vertex -32.093 -31.103 1.500
      vertex -31.103 -32.093 1.500
    endloop
  endfacet
  facet normal 0.00000 0.00000 -1.00000
    outer loop
      vertex 32.093 31.103 2.800
      vertex -31.103 -32.093 2.800
      vertex -32.093 -31.103 2.800
    endloop
  endfacet
  facet normal -0.00000 0.00000 -1.00000
    outer loop
      vertex 32.093 31.103 2.800
      vertex -32.093 -31.103 2.800
      vertex 31.103 32.093 2.800
    endloop
  endfacet
  facet normal -0.70711 0.70711 0.00000
    outer loop
      vertex 32.093 31.103 1.500
      vertex -31.103 -32.093 1.500
      vertex -31.103 -32.093 2.800
    endloop
  endfacet
  facet normal -0.70711 0.70711 0.00000
    outer loop
      vertex 32.093 31.103 1.500
      vertex -31.103 -32.093 2.800
      vertex 32.093 31.103 2.800
    endloop
  endfacet
  facet normal 0.70711 0.70711 0.00000
    outer loop
      vertex -31.103 -32.093 1.500
      vertex -32.093 -31.103 1.500
      vertex -32.093 -31.103 2.800
    endloop
  endfacet
  facet normal 0.70711 0.70711 -0.00000
    outer loop
      vertex -31.103 -32.093 1.500
      vertex -32.093 -31.103 2.800
      vertex -31.103 -32.093 2.800
    endloop
  endfacet
  facet normal 0.70711 -0.70711 0.00000
    outer loop
      vertex -32.093 -31.103 1.500
      vertex 31.103 32.093 1.500
      vertex 31.103 32.093 2.800
    endloop
  endfacet
  facet normal 0.70711 -0.70711 0.00000
    outer loop
      vertex -32.093 -31.103 1.500
      vertex 31.103 32.093 2.800
      vertex -32.093 -31.103 2.800
    endloop
  endfacet
  facet normal -0.70711 -0.70711 0.00000
    outer loop
      vertex 31.103 32.093 1.500
      vertex 32.093 31.103 1.500
      vertex 32.093 31.103 2.800
    endloop
  endfacet
  facet normal -0.70711 -0.70711 0.00000
    outer loop
      vertex 31.103 32.093 1.500
      vertex 32.093 31.103 2.800
      vertex 31.103 32.093 2.800
    endloop
  endfacet
  facet normal 0.00000 0.00000 1.00000
    outer loop
      vertex -35.638 31.866 1.500
      vertex -36.931 31.330 1.500
      vertex -3.960 -48.268 1.500
    endloop
  endfacet
  facet normal 0.00000 0.00000 1.00000
    outer loop
      vertex -35.638 31.866 1.500
      vertex -3.960 -48.268 1.500
      vertex -2.667 -47.732 1.500
    endloop
  endfacet
  facet normal 0.00000 0.00000 -1.00000
    outer loop
      vertex -35.638 31.866 2.800
      vertex -2.667 -47.732 2.800
      vertex -3.960 -48.268 2.800
    endloop
  endfacet
  facet normal 0.00000 -0.00000 -1.00000
    outer loop
      vertex -35.638 31.866 2.800
      vertex -3.960 -48.268 2.800
      vertex -36.931 31.330 2.800
    endloop
  endfacet
  facet normal -0.92388 -0.38268 0.00000
    outer loop
      vertex -35.638 31.866 1.500
      vertex -2.667 -47.732 1.500
      vertex -2.667 -47.732 2.800
    endloop
  endfacet
  facet normal -0.92388 -0.38268 0.00000
    outer loop
      vertex -35.638 31.866 1.500
      vertex -2.667 -47.732 2.800
      vertex -35.638 31.866 2.800
    endloop
  endfacet
  facet normal -0.38268 0.92388 0.00000
    outer loop
      vertex -2.667 -47.732 1.500
      vertex -3.960 -48.268 1.500
      vertex -3.960 -48.268 2.800
    endloop
  endfacet
  facet normal -0.38268 0.92388 0.00000
    outer loop
      vertex -2.667 -47.732 1.500
      vertex -3.960 -48.268 2.800
      vertex -2.667 -47.732 2.800
    endloop
  endfacet
  facet normal 0.92388 0.38268 0.00000
    outer loop
      vertex -3.960 -48.268 1.500
      vertex -36.931 31.330 1.500
      vertex -36.931 31.330 2.800
    endloop
  endfacet
  facet normal 0.92388 0.38268 -0.00000
    outer loop
      vertex -3.960 -48.268 1.500
      vertex -36.931 31.330 2.800
      vertex -3.960 -48.268 2.800
    endloop
  endfacet
  facet normal 0.38268 -0.92388 0.00000
    outer loop
      vertex -36.931 31.330 1.500
      vertex -35.638 31.866 1.500
      vertex -35.638 31.866 2.800
    endloop
  endfacet
  facet normal 0.38268 -0.92388 0.00000
    outer loop
      vertex -36.931 31.330 1.500
      vertex -35.638 31.866 2.800
      vertex -36.931 31.330 2.800
    endloop
  endfacet
  facet normal 0.00000 0.00000 1.00000
    outer loop
      vertex -31.103 32.093 1.500
      vertex -32.093 31.103 1.500
      vertex 31.103 -32.093 1.500
    endloop
  endfacet
  facet normal 0.00000 0.00000 1.00000
    outer loop
      vertex -31.103 32.093 1.500
      vertex 31.103 -32.093 1.500
      vertex 32.093 -31.103 1.500
    endloop
  endfacet
  facet normal 0.00000 0.00000 -1.00000
    outer loop
      vertex -31.103 32.093 2.800
      vertex 32.093 -31.103 2.800
      vertex 31.103 -32.093 2.800
    endloop
  endfacet
  facet normal 0.00000 -0.00000 -1.00000
    outer loop
      vertex -31.103 32.093 2.800
      vertex 31.103 -32.093 2.800
      vertex -32.093 31.103 2.800
    endloop
  endfacet
  facet normal -0.70711 -0.70711 0.00000
    outer loop
      vertex -31.103 32.093 1.500
      vertex 32.093 -31.103 1.500
      vertex 32.093 -31.103 2.800
    endloop
  endfacet
  facet normal -0.70711 -0.70711 0.00000
    outer loop
      vertex -31.103 32.093 1.500
      vertex 32.093 -31.103 2.800
      vertex -31.103 32.093 2.800
    endloop
  endfacet
  facet normal -0.70711 0.70711 0.00000
    outer loop
      vertex 32.093 -31.103 1.500
      vertex 31.103 -32.093 1.500
      vertex 31.103 -32.093 2.800
    endloop
  endfacet
  facet normal -0.70711 0.70711 0.00000
    outer loop
      vertex 32.093 -31.103 1.500
      vertex 31.103 -32.093 2.800
      vertex 32.093 -31.103 2.800
    endloop
  endfacet
  facet normal 0.70711 0.70711 0.00000
    outer loop
      vertex 31.103 -32.093 1.500
      vertex -32.093 31.103 1.500
      vertex -32.093 31.103 2.800
    endloop
  endfacet
  facet normal 0.70711 0.70711 -0.00000
    outer loop
      vertex 31.103 -32.093 1.500
      vertex -32.093 31.103 2.800
      vertex 31.103 -32.093 2.800
    endloop
  endfacet
  facet normal 0.70711 -0.70711 0.00000
    outer loop
      vertex -32.093 31.103 1.500
      vertex -31.103 32.093 1.500
      vertex -31.103 32.093 2.800
    endloop
  endfacet
  facet normal 0.70711 -0.70711 0.00000
    outer loop
      vertex -32.093 31.103 1.500
      vertex -31.103 32.093 2.800
      vertex -32.093 31.103 2.800
    endloop
  endfacet
  facet normal 0.00000 0.00000 1.00000
    outer loop
      vertex -31.598 40.298 1.500
      vertex -31.598 38.898 1.500
      vertex 31.598 38.898 1.500
    endloop
  endfacet
  facet normal 0.00000 0.00000 1.00000
    outer loop
      vertex -31.598 40.298 1.500
      vertex 31.598 38.898 1.500
      vertex 31.598 40.298 1.500
    endloop
  endfacet
  facet normal 0.00000 0.00000 -1.00000
    outer loop
      vertex -31.598 40.298 2.800
      vertex 31.598 40.298 2.800
      vertex 31.598 38.898 2.800
    endloop
  endfacet
  facet normal 0.00000 0.00000 -1.00000
    outer loop
      vertex -31.598 40.298 2.800
      vertex 31.598 38.898 2.800
      vertex -31.598 38.898 2.800
    endloop
  endfacet
  facet normal -0.00000 -1.00000 0.00000
    outer loop
      vertex -31.598 40.298 1.500
      vertex 31.598 40.298 1.500
      vertex 31.598 40.298 2.800
    endloop
  endfacet
  facet normal -0.00000 -1.00000 0.00000
    outer loop
      vertex -31.598 40.298 1.500
      vertex 31.598 40.298 2.800
      vertex -31.598 40.298 2.800
    endloop
  endfacet
  facet normal -1.00000 0.00000 0.00000
    outer loop
      vertex 31.598 40.298 1.500
      vertex 31.598 38.898 1.500
      vertex 31.598 38.898 2.800
    endloop
  endfacet
  facet normal -1.00000 0.00000 0.00000
    outer loop
      vertex 31.598 40.298 1.500
      vertex 31.598 38.898 2.800
      vertex 31.598 40.298 2.800
    endloop
  endfacet
  facet normal 0.00000 1.00000 0.00000
    outer loop
      vertex 31.598 38.898 1.500
      vertex -31.598 38.898 1.500
      vertex -31.598 38.898 2.800
    endloop
  endfacet
  facet normal 0.00000 1.00000 -0.00000
    outer loop
      vertex 31.598 38.898 1.500
      vertex -31.598 38.898 2.800
      vertex 31.598 38.898 2.800
    endloop
  endfacet
  facet normal 1.00000 0.00000 0.00000
    outer loop
      vertex -31.598 38.898 1.500
      vertex -31.598 40.298 1.500
      vertex -31.598 40.298 2.800
    endloop
  endfacet
  facet normal 1.00000 0.00000 0.00000
    outer loop
      vertex -31.598 38.898 1.500
      vertex -31.598 40.298 2.800
      vertex -31.598 38.898 2.800
    endloop
  endfacet
  facet normal 0.00000 0.00000 1.00000
    outer loop
      vertex -47.505 -7.505 1.500
      vertex -48.495 -8.495 1.500
      vertex -8.495 -48.495 1.500
    endloop
  endfacet
  facet normal 0.00000 0.00000 1.00000
    outer loop
      vertex -47.505 -7.505 1.500
      vertex -8.495 -48.495 1.500
      vertex -7.505 -47.505 1.500
    endloop
  endfacet
  facet normal 0.00000 0.00000 -1.00000
    outer loop
      vertex -47.505 -7.505 2.800
      vertex -7.505 -47.505 2.800
      vertex -8.495 -48.495 2.800
    endloop
  endfacet
  facet normal 0.00000 -0.00000 -1.00000
    outer loop
      vertex -47.505 -7.505 2.800
      vertex -8.495 -48.495 2.800
      vertex -48.495 -8.495 2.800
    endloop
  endfacet
  facet normal -0.70711 -0.70711 0.00000
    outer loop
      vertex -47.505 -7.505 1.500
      vertex -7.505 -47.505 1.500
      vertex -7.505 -47.505 2.800
    endloop
  endfacet
  facet normal -0.70711 -0.70711 0.00000
    outer loop
      vertex -47.505 -7.505 1.500
      vertex -7.505 -47.505 2.800
      vertex -47.505 -7.505 2.800
    endloop
  endfacet
  facet normal -0.70711 0.70711 0.00000
    outer loop
      vertex -7.505 -47.505 1.500
      vertex -8.495 -48.495 1.500
      vertex -8.495 -48.495 2.800
    endloop
  endfacet
  facet normal -0.70711 0.70711 0.00000
    outer loop
      vertex -7.505 -47.505 1.500
      vertex -8.495 -48.495 2.800
      vertex -7.505 -47.505 2.800
    endloop
  endfacet
  facet normal 0.70711 0.70711 0.00000
    outer loop
      vertex -8.495 -48.495 1.500
      vertex -48.495 -8.495 1.500
      vertex -48.495 -8.495 2.800
    endloop
  endfacet
  facet normal 0.70711 0.70711 -0.00000
    outer loop
      vertex -8.495 -48.495 1.500
      vertex -48.495 -8.495 2.800
      vertex -8.495 -48.495 2.800
    endloop
  endfacet
  facet normal 0.70711 -0.70711 0.00000
    outer loop
      vertex -48.495 -8.495 1.500
      vertex -47.505 -7.505 1.500
      vertex -47.505 -7.505 2.800
    endloop
  endfacet
  facet normal 0.70711 -0.70711 0.00000
    outer loop
      vertex -48.495 -8.495 1.500
      vertex -47.505 -7.505 2.800
      vertex -48.495 -8.495 2.800
    endloop
  endfacet
  facet normal 0.00000 0.00000 1.00000
    outer loop
      vertex -31.330 -42.265 1.500
      vertex -31.866 -43.558 1.500
      vertex -8.268 -53.333 1.500
    endloop
  endfacet
  facet normal 0.00000 0.00000 1.00000
    outer loop
      vertex -31.330 -42.265 1.500
      vertex -8.268 -53.333 1.500
      vertex -7.732 -52.040 1.500
    endloop
  endfacet
  facet normal 0.00000 0.00000 -1.00000
    outer loop
      vertex -31.330 -42.265 2.800
      vertex -7.732 -52.040 2.800
      vertex -8.268 -53.333 2.800
    endloop
  endfacet
  facet normal 0.00000 -0.00000 -1.00000
    outer loop
      vertex -31.330 -42.265 2.800
      vertex -8.268 -53.333 2.800
      vertex -31.866 -43.558 2.800
    endloop
  endfacet
  facet normal -0.38268 -0.92388 0.00000
    outer loop
      vertex -31.330 -42.265 1.500
      vertex -7.732 -52.040 1.500
      vertex -7.732 -52.040 2.800
    endloop
  endfacet
  facet normal -0.38268 -0.92388 0.00000
    outer loop
      vertex -31.330 -42.265 1.500
      vertex -7.732 -52.040 2.800
      vertex -31.330 -42.265 2.800
    endloop
  endfacet
  facet normal -0.92388 0.38268 0.00000
    outer loop
      vertex -7.732 -52.040 1.500
      vertex -8.268 -53.333 1.500
      vertex -8.268 -53.333 2.800
    endloop
  endfacet
  facet normal -0.92388 0.38268 0.00000
    outer loop
      vertex -7.732 -52.040 1.500
      vertex -8.268 -53.333 2.800
      vertex -7.732 -52.040 2.800
    endloop
  endfacet
  facet normal 0.38268 0.92388 0.00000
    outer loop
      vertex -8.268 -53.333 1.500
      vertex -31.866 -43.558 1.500
      vertex -31.866 -43.558 2.800
    endloop
  endfacet
  facet normal 0.38268 0.92388 -0.00000
    outer loop
      vertex -8.268 -53.333 1.500
      vertex -31.866 -43.558 2.800
      vertex -8.268 -53.333 2.800
    endloop
  endfacet
  facet normal 0.92388 -0.38268 0.00000
    outer loop
      vertex -31.866 -43.558 1.500
      vertex -31.330 -42.265 1.500
      vertex -31.330 -42.265 2.800
    endloop
  endfacet
  facet normal 0.92388 -0.38268 0.00000
    outer loop
      vertex -31.866 -43.558 1.500
      vertex -31.330 -42.265 2.800
      vertex -31.866 -43.558 2.800
    endloop
  endfacet
  facet normal 0.00000 0.00000 1.00000
    outer loop
      vertex -31.598 -38.898 1.500
      vertex -31.598 -40.298 1.500
      vertex 31.598 -40.298 1.500
    endloop
  endfacet
  facet normal -0.00000 0.00000 1.00000
    outer loop
      vertex -31.598 -38.898 1.500
      vertex 31.598 -40.298 1.500
      vertex 31.598 -38.898 1.500
    endloop
  endfacet
  facet normal 0.00000 0.00000 -1.00000
    outer loop
      vertex -31.598 -38.898 2.800
      vertex 31.598 -38.898 2.800
      vertex 31.598 -40.298 2.800
    endloop
  endfacet
  facet normal 0.00000 0.00000 -1.00000
    outer loop
      vertex -31.598 -38.898 2.800
      vertex 31.598 -40.298 2.800
      vertex -31.598 -40.298 2.800
    endloop
  endfacet
  facet normal 0.00000 -1.00000 0.00000
    outer loop
      vertex -31.598 -38.898 1.500
      vertex 31.598 -38.898 1.500
      vertex 31.598 -38.898 2.800
    endloop
  endfacet
  facet normal 0.00000 -1.00000 0.00000
    outer loop
      vertex -31.598 -38.898 1.500
      vertex 31.598 -38.898 2.800
      vertex -31.598 -38.898 2.800
    endloop
  endfacet
  facet normal -1.00000 0.00000 0.00000
    outer loop
      vertex 31.598 -38.898 1.500
      vertex 31.598 -40.298 1.500
      vertex 31.598 -40.298 2.800
    endloop
  endfacet
  facet normal -1.00000 0.00000 0.00000
    outer loop
      vertex 31.598 -38.898 1.500
      vertex 31.598 -40.298 2.800
      vertex 31.598 -38.898 2.800
    endloop
  endfacet
  facet normal 0.00000 1.00000 0.00000
    outer loop
      vertex 31.598 -40.298 1.500
      vertex -31.598 -40.298 1.500
      vertex -31.598 -40.298 2.800
    endloop
  endfacet
  facet normal 0.00000 1.00000 -0.00000
    outer loop
      vertex 31.598 -40.298 1.500
      vertex -31.598 -40.298 2.800
      vertex 31.598 -40.298 2.800
    endloop
  endfacet
  facet normal 1.00000 0.00000 0.00000
    outer loop
      vertex -31.598 -40.298 1.500
      vertex -31.598 -38.898 1.500
      vertex -31.598 -38.898 2.800
    endloop
  endfacet
  facet normal 1.00000 0.00000 0.00000
    outer loop
      vertex -31.598 -40.298 1.500
      vertex -31.598 -38.898 2.800
      vertex -31.598 -40.298 2.800
    endloop
  endfacet
  facet normal -0.00000 0.00000 1.00000
    outer loop
      vertex -31.866 -35.638 1.500
      vertex -31.330 -36.931 1.500
      vertex 48.268 -3.960 1.500
    endloop
  endfacet
  facet normal 0.00000 0.00000 1.00000
    outer loop
      vertex -31.866 -35.638 1.500
      vertex 48.268 -3.960 1.500
      vertex 47.732 -2.667 1.500
    endloop
  endfacet
  facet normal 0.00000 0.00000 -1.00000
    outer loop
      vertex -31.866 -35.638 2.800
      vertex 47.732 -2.667 2.800
      vertex 48.268 -3.960 2.800
    endloop
  endfacet
  facet normal 0.00000 0.00000 -1.00000
    outer loop
      vertex -31.866 -35.638 2.800
      vertex 48.268 -3.960 2.800
      vertex -31.330 -36.931 2.800
    endloop
  endfacet
  facet normal 0.38268 -0.92388 0.00000
    outer loop
      vertex -31.866 -35.638 1.500
      vertex 47.732 -2.667 1.500
      vertex 47.732 -2.667 2.800
    endloop
  endfacet
  facet normal 0.38268 -0.92388 0.00000
    outer loop
      vertex -31.866 -35.638 1.500
      vertex 47.732 -2.667 2.800
      vertex -31.866 -35.638 2.800
    endloop
  endfacet
  facet normal -0.92388 -0.38268 0.00000
    outer loop
      vertex 47.732 -2.667 1.500
      vertex 48.268 -3.960 1.500
      vertex 48.268 -3.960 2.800
    endloop
  endfacet
  facet normal -0.92388 -0.38268 0.00000
    outer loop
      vertex 47.732 -2.667 1.500
      vertex 48.268 -3.960 2.800
      vertex 47.732 -2.667 2.800
    endloop
  endfacet
  facet normal -0.38268 0.92388 0.00000
    outer loop
      vertex 48.268 -3.960 1.500
      vertex -31.330 -36.931 1.500
      vertex -31.330 -36.931 2.800
    endloop
  endfacet
  facet normal -0.38268 0.92388 0.00000
    outer loop
      vertex 48.268 -3.960 1.500
      vertex -31.330 -36.931 2.800
      vertex 48.268 -3.960 2.800
    endloop
  endfacet
  facet normal 0.92388 0.38268 0.00000
    outer loop
      vertex -31.330 -36.931 1.500
      vertex -31.866 -35.638 1.500
      vertex -31.866 -35.638 2.800
    endloop
  endfacet
  facet normal 0.92388 0.38268 -0.00000
    outer loop
      vertex -31.330 -36.931 1.500
      vertex -31.866 -35.638 2.800
      vertex -31.330 -36.931 2.800
    endloop
  endfacet
  facet normal -0.00000 0.00000 1.00000
    outer loop
      vertex -32.093 -31.103 1.500
      vertex -31.103 -32.093 1.500
      vertex 32.093 31.103 1.500
    endloop
  endfacet
  facet normal 0.00000 0.00000 1.00000
    outer loop
      vertex -32.093 -31.103 1.500
      vertex 32.093 31.103 1.500
      vertex 31.103 32.093 1.500
    endloop
  endfacet
  facet normal 0.00000 0.00000 -1.00000
    outer loop
      vertex -32.093 -31.103 2.800
      vertex 31.103 32.093 2.800
      vertex 32.093 31.103 2.800
    endloop
  endfacet
  facet normal 0.00000 0.00000 -1.00000
    outer loop
      vertex -32.093 -31.103 2.800
      vertex 32.093 31.103 2.800
      vertex -31.103 -32.093 2.800
    endloop
  endfacet
  facet normal 0.70711 -0.70711 0.00000
    outer loop
      vertex -32.093 -31.103 1.500
      vertex 31.103 32.093 1.500
      vertex 31.103 32.093 2.800
    endloop
  endfacet
  facet normal 0.70711 -0.70711 0.00000
    outer loop
      vertex -32.093 -31.103 1.500
      vertex 31.103 32.093 2.800
      vertex -32.093 -31.103 2.800
    endloop
  endfacet
  facet normal -0.70711 -0.70711 0.00000
    outer loop
      vertex 31.103 32.093 1.500
      vertex 32.093 31.103 1.500
      vertex 32.093 31.103 2.800
    endloop
  endfacet
  facet normal -0.70711 -0.70711 0.00000
    outer loop
      vertex 31.103 32.093 1.500
      vertex 32.093 31.103 2.800
      vertex 31.103 32.093 2.800
    endloop
  endfacet
  facet normal -0.70711 0.70711 0.00000
    outer loop
      vertex 32.093 31.103 1.500
      vertex -31.103 -32.093 1.500
      vertex -31.103 -32.093 2.800
    endloop
  endfacet
  facet normal -0.70711 0.70711 0.00000
    outer loop
      vertex 32.093 31.103 1.500
      vertex -31.103 -32.093 2.800
      vertex 32.093 31.103 2.800
    endloop
  endfacet
  facet normal 0.70711 0.70711 0.00000
    outer loop
      vertex -31.103 -32.093 1.500
      vertex -32.093 -31.103 1.500
      vertex -32.093 -31.103 2.800
    endloop
  endfacet
  facet normal 0.70711 0.70711 -0.00000
    outer loop
      vertex -31.103 -32.093 1.500
      vertex -32.093 -31.103 2.800
      vertex -31.103 -32.093 2.800
    endloop
  endfacet
  facet normal 0.00000 0.00000 1.00000
    outer loop
      vertex -40.298 -31.598 1.500
      vertex -38.898 -31.598 1.500
      vertex -38.898 31.598 1.500
    endloop
  endfacet
  facet normal 0.00000 0.00000 1.00000
    outer loop
      vertex -40.298 -31.598 1.500
      vertex -38.898 31.598 1.500
      vertex -40.298 31.598 1.500
    endloop
  endfacet
  facet normal 0.00000 0.00000 -1.00000
    outer loop
      vertex -40.298 -31.598 2.800
      vertex -40.298 31.598 2.800
      vertex -38.898 31.598 2.800
    endloop
  endfacet
  facet normal 0.00000 0.00000 -1.00000
    outer loop
      vertex -40.298 -31.598 2.800
      vertex -38.898 31.598 2.800
      vertex -38.898 -31.598 2.800
    endloop
  endfacet
  facet normal 1.00000 -0.00000 0.00000
    outer loop
      vertex -40.298 -31.598 1.500
      vertex -40.298 31.598 1.500
      vertex -40.298 31.598 2.800
    endloop
  endfacet
  facet normal 1.00000 -0.00000 0.00000
    outer loop
      vertex -40.298 -31.598 1.500
      vertex -40.298 31.598 2.800
      vertex -40.298 -31.598 2.800
    endloop
  endfacet
  facet normal 0.00000 -1.00000 0.00000
    outer loop
      vertex -40.298 31.598 1.500
      vertex -38.898 31.598 1.500
      vertex -38.898 31.598 2.800
    endloop
  endfacet
  facet normal 0.00000 -1.00000 0.00000
    outer loop
      vertex -40.298 31.598 1.500
      vertex -38.898 31.598 2.800
      vertex -40.298 31.598 2.800
    endloop
  endfacet
  facet normal -1.00000 0.00000 0.00000
    outer loop
      vertex -38.898 31.598 1.500
      vertex -38.898 -31.598 1.500
      vertex -38.898 -31.598 2.800
    endloop
  endfacet
  facet normal -1.00000 0.00000 0.00000
    outer loop
      vertex -38.898 31.598 1.500
      vertex -38.898 -31.598 2.800
      vertex -38.898 31.598 2.800
    endloop
  endfacet
  facet normal 0.00000 1.00000 0.00000
    outer loop
      vertex -38.898 -31.598 1.500
      vertex -40.298 -31.598 1.500
      vertex -40.298 -31.598 2.800
    endloop
  endfacet
  facet normal 0.00000 1.00000 -0.00000
    outer loop
      vertex -38.898 -31.598 1.500
      vertex -40.298 -31.598 2.800
      vertex -38.898 -31.598 2.800
    endloop
  endfacet
endsolid CIP_Architecture
```

<!-- CIP-3D-END -->

---

Encuéntrame en [LinkedIn](https://linkedin.com/in/anthony-se).
