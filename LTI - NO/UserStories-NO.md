# ChatGPT 5.2
# Prompt inicial, simple y sin detalles

## Prompt del usuario

Genera un backlog de producto de 10 user stories para un sistema de ATS (Aplicant Tracking System) basado en la documentación.

## Respuesta del asistente

A continuación tienes un **backlog de 10 user stories** (MVP) para LTI ATS, derivado de las **funciones core** y casos de uso de la documentación :contentReference[oaicite:0]{index=0}.

---

## Backlog MVP (10 User Stories)

### US-01 — Usuarios y roles (Admin/Recruiter/Hiring Manager)
**Como** Admin del tenant, **quiero** crear/gestionar usuarios y asignar roles, **para** controlar permisos y colaboración interna. :contentReference[oaicite:1]{index=1}  
**Prioridad:** P0 — **Esfuerzo:** M  
**Criterios de aceptación:**
- Puedo crear/activar/desactivar usuarios del tenant.
- Puedo asignar rol (ADMIN/RECRUITER/HIRING_MANAGER).
- Un usuario sin permisos no puede acceder a módulos restringidos.

---

### US-02 — Crear/editar vacante
**Como** Recruiter, **quiero** crear y editar vacantes con sus campos básicos, **para** iniciar y mantener procesos de selección en un solo lugar. :contentReference[oaicite:2]{index=2}  
**Prioridad:** P0 — **Esfuerzo:** M  
**Criterios de aceptación:**
- Puedo crear una vacante con título, área, ubicación, tipo de contrato y seniority.
- Puedo editar los datos de la vacante y verlos actualizados.
- Se valida obligatoriedad y formatos básicos.

---

### US-03 — Pausar/cerrar vacante y asignar responsables
**Como** Recruiter, **quiero** pausar/cerrar vacantes y asignar hiring manager, **para** reflejar el estado real del proceso y responsabilidades. :contentReference[oaicite:3]{index=3}  
**Prioridad:** P0 — **Esfuerzo:** S  
**Criterios de aceptación:**
- Puedo cambiar estado a OPEN/PAUSED/CLOSED.
- Al pausar, la vacante no acepta nuevas postulaciones (si aplica formulario).
- Puedo asignar recruiter responsable y hiring manager.

---

### US-04 — Configurar pipeline por vacante
**Como** Recruiter, **quiero** definir/ordenar etapas del pipeline de una vacante, **para** adaptar el flujo a mi proceso sin complejidad. :contentReference[oaicite:4]{index=4}  
**Prioridad:** P0 — **Esfuerzo:** M  
**Criterios de aceptación:**
- Puedo añadir, renombrar, reordenar y eliminar etapas con reglas básicas.
- El pipeline mantiene una etapa inicial y una final.
- Los cambios impactan el flujo de candidatos de esa vacante.

---

### US-05 — Vista kanban y movimiento de candidatos entre etapas (con historial)
**Como** Recruiter, **quiero** ver el pipeline tipo kanban y mover candidatos entre etapas, **para** gestionar el avance con trazabilidad. :contentReference[oaicite:5]{index=5}  
**Prioridad:** P0 — **Esfuerzo:** L  
**Criterios de aceptación:**
- Veo columnas por etapa y candidatos dentro de cada una.
- Puedo mover candidatos (drag & drop o acción equivalente).
- Se registra historial de etapa (entrada/salida y usuario que cambió).

---

### US-06 — Postulación pública por formulario (datos + CV + consentimiento)
**Como** Candidato, **quiero** postularme desde un formulario web y adjuntar mi CV, **para** aplicar fácilmente a una vacante. :contentReference[oaicite:6]{index=6}  
**Prioridad:** P0 — **Esfuerzo:** L  
**Criterios de aceptación:**
- El formulario valida campos obligatorios, email y tipo/tamaño de CV.
- Debo aceptar consentimiento de datos para enviar la postulación.
- Al enviar, se crea candidato + aplicación y queda en etapa inicial.

---

### US-07 — Confirmación automática de recepción al candidato
**Como** Candidato, **quiero** recibir un email de confirmación al postular, **para** saber que mi postulación fue recibida. :contentReference[oaicite:7]{index=7}  
**Prioridad:** P0 — **Esfuerzo:** S  
**Criterios de aceptación:**
- Se envía un email usando una plantilla (mínimo: “postulación recibida”).
- Queda registro del email asociado al candidato/aplicación.
- Si el envío falla, el sistema registra el estado (p. ej. FAILED).

---

### US-08 — Captura de candidatos vía email (CV → candidato/aplicación)
**Como** Recruiter, **quiero** que los CV recibidos en una dirección de email se transformen en candidatos, **para** evitar carga manual desde correo. :contentReference[oaicite:8]{index=8}  
**Prioridad:** P0 — **Esfuerzo:** L  
**Criterios de aceptación:**
- Existe un email “inbox” general o por vacante para recepción.
- Si llega un email con adjunto válido, se crea candidato/aplicación.
- El CV queda adjunto y el candidato aparece en etapa inicial.

---

### US-09 — Base de candidatos: búsqueda y filtros básicos
**Como** Recruiter, **quiero** buscar y filtrar candidatos por criterios comunes, **para** encontrarlos rápido y operar el día a día. :contentReference[oaicite:9]{index=9}  
**Prioridad:** P0 — **Esfuerzo:** M  
**Criterios de aceptación:**
- Búsqueda por texto (nombre/email/teléfono).
- Filtros por vacante, etapa, tags, estado y fecha de creación.
- Resultados paginados y con columnas mínimas (nombre, vacante, etapa).

---

### US-10 — Ficha 360° del candidato (timeline, notas, tags, adjuntos)
**Como** Hiring Manager, **quiero** ver una ficha completa del candidato, **para** revisar contexto y decidir con mejor información. :contentReference[oaicite:10]{index=10}  
**Prioridad:** P0 — **Esfuerzo:** M  
**Criterios de aceptación:**
- Veo datos del candidato, CV/adjuntos y vacantes/procesos asociados.
- Veo un timeline con cambios de etapa, entrevistas y comunicaciones.
- Puedo añadir notas internas y tags visibles para el equipo.


# ChatGPT 5.2
# Prompt Estructurado

## Prompt del usuario (inicial)

```markdown
## Rol
Eres un Product Owner con mucha experiencia en sistemas  ATS (Aplicant Tracking System) trabajando para las mejores plataformas que hay en el mercado

## Contexto
He comenzado a trabajar en el proyecto de un ATS , ya tenemos el diseño con las principales funcionalidades para el MVP, la cual adjunto

## Tarea
Genera un backlog de producto de 10 user stories principales para el MVP

## Salida 
* Enfocarse en el usuario: Las user stories deben estar escritas desde la perspectiva del usuario final, no desde la perspectiva interna de la organización.
Utilizar personajes o "personas" para entender mejor las necesidades y objetivos de los usuarios.
* Mantener un formato simple y conciso: Seguir el formato estándar: "Como [tipo de usuario], quiero [realizar una acción] para [obtener un beneficio]".
Evitar detalles técnicos o instrucciones de implementación.
Mantener las historias lo suficientemente pequeñas y entregables en un sprint.
* Priorizar y estimar: Priorizar las historias de usuario en función de su valor para el negocio y el usuario.
Estimar el esfuerzo requerido para implementar cada historia.
Fomentar la colaboración: Escribir las historias de usuario de manera colaborativa con el equipo de desarrollo.
Usar las historias de usuario como punto de partida para conversaciones más profundas.
* Incluir criterios de aceptación: Definir claramente los criterios que deben cumplirse para considerar una historia "terminada".
Evitar centrarse en cómo se construirá la funcionalidad.
```

---

## Respuesta (Backlog MVP — ATS: 10 User Stories)

Personas consideradas:
- **Admin de RRHH**
- **Recruiter**
- **Hiring Manager**
- **Candidato**

> **Estimación**: Story Points (1–13) como esfuerzo relativo.

---

### 1) Gestión de usuarios y roles
**Como Admin de RRHH, quiero invitar y gestionar usuarios con roles (Admin/Recruiter/Hiring Manager) para controlar quién accede a vacantes y candidatos.**  
**Prioridad:** P0 — **Estimación:** 5

**Criterios de aceptación**
- Puedo crear/invitar un usuario con **nombre, email y rol**.
- Puedo **activar/desactivar** un usuario.
- Un Hiring Manager puede ver solo lo necesario para colaborar (vacantes/candidatos asignados o permitidos por el sistema).
- Si un usuario no tiene permiso, el sistema **bloquea el acceso** y lo comunica claramente.

---

### 2) Crear y editar vacantes
**Como Recruiter, quiero crear y editar una vacante con información básica y responsables para iniciar un proceso de selección ordenado.**  
**Prioridad:** P0 — **Estimación:** 5

**Criterios de aceptación**
- Puedo crear una vacante con campos mínimos: **título, área, ubicación, tipo de contrato, seniority** (y opcionalmente rango salarial).
- Puedo asignar **Recruiter responsable** y **Hiring Manager**.
- Puedo editar la vacante y ver confirmación de cambios guardados.
- Los campos obligatorios se validan (no permite guardar incompleto).

---

### 3) Listado y estado de vacantes (abierta/pausada/cerrada)
**Como Recruiter, quiero ver un listado de vacantes y poder pausar/cerrar una vacante para reflejar el estado real del proceso.**  
**Prioridad:** P0 — **Estimación:** 3

**Criterios de aceptación**
- Veo un listado con vacantes y su **estado** (abierta/pausada/cerrada).
- Puedo filtrar al menos por **estado**.
- Puedo cambiar el estado a **pausada** o **cerrada** y el cambio se refleja en el listado.
- Una vacante cerrada no acepta nuevas postulaciones desde su formulario público.

---

### 4) Pipeline visual por vacante y movimiento de candidatos
**Como Recruiter, quiero gestionar candidatos en un pipeline visual por etapas para entender el estado del proceso y avanzar candidatos rápidamente.**  
**Prioridad:** P0 — **Estimación:** 8

**Criterios de aceptación**
- Veo un **tablero por vacante** con etapas estándar (Aplicación → Screening → Entrevistas → Oferta → Contratado/No contratado).
- Puedo **mover** un candidato de una etapa a otra.
- El sistema registra la **etapa actual** del candidato en esa vacante.
- Si no tengo permisos, no puedo mover candidatos y se informa el motivo.

---

### 5) Postulación pública: formulario + CV + consentimiento + confirmación
**Como Candidato, quiero postularme desde un formulario público adjuntando mi CV y dando consentimiento para que mi postulación llegue correctamente al equipo.**  
**Prioridad:** P0 — **Estimación:** 8

**Criterios de aceptación**
- Puedo abrir un link público de una vacante y completar datos mínimos (nombre, email, etc.).
- Puedo adjuntar CV (con validación de tipo/tamaño).
- Debo aceptar consentimiento de tratamiento de datos para enviar.
- Al enviar, veo un mensaje de confirmación y recibo un email de “postulación recibida”.
- La postulación crea el candidato y aparece en la **primera etapa** del pipeline de esa vacante.

---

### 6) Alta manual de candidato (referidos) y asociación a vacante
**Como Recruiter, quiero crear un candidato manualmente y asociarlo a una vacante para gestionar referidos o perfiles que llegaron fuera del formulario.**  
**Prioridad:** P0 — **Estimación:** 3

**Criterios de aceptación**
- Puedo crear un candidato con datos básicos (nombre, email/teléfono) y adjuntar CV si corresponde.
- Puedo asociarlo a una vacante específica o dejarlo en el pool general.
- Si lo asocio a una vacante, aparece en la etapa inicial del pipeline.

---

### 7) Ficha 360° del candidato (perfil + timeline + adjuntos)
**Como Recruiter, quiero ver una ficha 360° del candidato con su información, adjuntos y eventos para tener contexto completo en un solo lugar.**  
**Prioridad:** P0 — **Estimación:** 8

**Criterios de aceptación**
- Veo datos del candidato, CV/adjuntos y su vacante(s) asociada(s).
- Veo un **historial/timeline** con cambios relevantes (por ejemplo, cambios de etapa).
- Puedo agregar **notas internas** visibles para el equipo.
- Puedo asignar **tags** (etiquetas) al candidato.

---

### 8) Búsqueda y filtrado básico de candidatos
**Como Recruiter o Hiring Manager, quiero buscar y filtrar candidatos para encontrar rápido perfiles y priorizar acciones.**  
**Prioridad:** P1 — **Estimación:** 5

**Criterios de aceptación**
- Puedo buscar por texto (al menos: nombre y email).
- Puedo filtrar por **vacante** y **etapa** (y opcionalmente tags/fecha).
- La lista muestra información mínima útil (nombre, vacante, etapa, última actualización).
- La lista soporta paginación si hay muchos resultados.

---

### 9) Programación y gestión de entrevistas
**Como Recruiter, quiero agendar entrevistas con fecha/hora, tipo y participantes para coordinar el proceso sin perder el control.**  
**Prioridad:** P1 — **Estimación:** 5

**Criterios de aceptación**
- Puedo crear una entrevista para una candidatura con fecha/hora, tipo y modalidad.
- Puedo asignar participantes internos.
- Puedo ver entrevistas **próximas** por vacante y/o por candidato.
- Puedo cambiar el estado de la entrevista (programada/completada/cancelada).

---

### 10) Feedback de entrevistas + decisión final (contratado/no contratado)
**Como Hiring Manager o Entrevistador, quiero dejar feedback y recomendación para tomar una decisión consistente sobre el candidato.**  
**Prioridad:** P1 — **Estimación:** 8

**Criterios de aceptación**
- Cada entrevistador puede cargar feedback con **puntuación, recomendación y comentario**.
- El Recruiter/Hiring Manager puede ver el feedback consolidado del candidato.
- Puedo marcar el resultado final del proceso como **Contratado** o **No contratado** (con motivo opcional).
- El estado final se refleja en el pipeline y en la ficha del candidato.

# ChatGPT 5.2  
# Prompt Generado con GPT Lyra
## Prompt (input original)
```text
Eres Product Owner senior especializado en ATS (Applicant Tracking Systems) con experiencia en los principales productos del mercado (Greenhouse, Lever, Workable, Teamtailor, etc.). Tu foco es maximizar valor de negocio y experiencia de usuario en un MVP.

Contexto (rellena/ajusta donde corresponda)

Visión del producto: Un ATS que permita a equipos de RR. HH. gestionar el ciclo completo de contratación con eficiencia y transparencia.

Mercado objetivo: [pymes / mid-market / enterprise]

Región y cumplimiento: [GDPR/EEA, EE. UU., LATAM]

Diseño/alcance actual del MVP (pégalo aquí):

[PEGA AQUÍ el diseño y las funcionalidades principales del MVP adjuntas]


Restricciones: time-to-market corto, presupuesto acotado, enfoque en “must-have” del proceso de contratación.

Personas clave:

Carla, Reclutadora: publica vacantes, filtra candidatos, coordina entrevistas.

Diego, Hiring Manager: revisa shortlist, califica entrevistas, decide contratación.

Ana, Candidata: aplica fácil, sigue el estado, agenda entrevistas.

Sofía, Admin de RR. HH.: configura permisos, flujos, cumplimiento y reportes básicos.

Tarea

Genera un backlog de 10 user stories principales para el MVP del ATS, enfocadas en el usuario final (no desde la perspectiva interna). Cada historia debe:

Seguir el formato: “Como [persona], quiero [acción] para [beneficio]”.

Ser pequeña y entregable en un sprint.

Incluir prioridad (orden 1–10, sin empates) basada en valor de negocio/usuario.

Incluir estimación en story points (escala 1,2,3,5,8).

Incluir criterios de aceptación claros con Given/When/Then (3–6 bullet points).

Evitar detalles técnicos o instrucciones de implementación.

Servir como base para conversación con el equipo (agrega breves notas de colaboración si aplica).

Consideraciones de priorización y alcance

Prioriza lo que desbloquea el flujo núcleo: publicación → postulaciones → selección → entrevistas → decisión → oferta.

Prefiere funcionalidades transversales (e.g., notificaciones, permisos básicos) sobre extras no críticos.

Diferir integraciones complejas salvo que sean imprescindibles para el flujo núcleo.

Formato de salida

Tabla del Backlog (10 filas) con columnas:
ID | Prioridad (1–10) | Persona | User Story | Valor para el usuario | Estimación (SP) | Dependencias (si las hay)

Criterios de aceptación por historia (debajo de cada fila, en bloque “CA:” con 3–6 Given/When/Then).

Notas de colaboración (opcionales por historia, 1–2 bullets, p. ej. preguntas abiertas para QA/UX/Dev).

Resumen final:

Mapa de flujo cubierto (qué etapas del funnel cubren las 10 historias).

Riesgos/Asunciones (máx. 5).

Sugerencias de próximos incrementos (3–5 para post-MVP).

Ejemplo de formato de una historia (plantilla)

ID: US-01 | Prioridad: 1 | Persona: Carla (Reclutadora)

User Story: Como reclutadora, quiero publicar una vacante en un formulario simple para empezar a recibir postulaciones rápidamente.

Valor: Acelera el inicio del proceso y visibilidad.

Estimación: 5 SP | Dependencias: estructura de puesto creada

CA:

Given que accedo a “Crear vacante”, When completo título, descripción y ubicación, Then puedo guardarla como “Borrador” o “Publicada”.

Given una vacante publicada, When la confirmo, Then se genera una URL pública con campos definidos por el admin.

Given errores de validación, When intento guardar, Then veo mensajes claros por campo.

Notas de colaboración: Alinear campos mínimos con Compliance; validar plantillas de descripción con UX.

Ahora, genera el backlog de 10 historias siguiendo estrictamente el formato anterior y ajustándolo al diseño del MVP pegado.
```

---

## Respuesta (output generado)
# Backlog MVP — LTI ATS (LATAM pymes/startups 50–200)

**Visión:** ATS para gestionar el ciclo completo de contratación con eficiencia y transparencia.  
**Mercado objetivo (asumido por el diseño):** pymes y startups 50–200 empleados en LATAM.  
**Cumplimiento (MVP):** GDPR/LGPD básico (consentimiento, “no contactar”, anonimización/eliminación bajo solicitud).

---

## Backlog (10 user stories)

| ID | Prioridad (1–10) | Persona | User Story | Valor para el usuario | Estimación (SP) | Dependencias (si las hay) |
|---|---:|---|---|---|---:|---|
| US-01 | 1 | Sofía (Admin RR. HH.) | Como admin de RR. HH., quiero invitar usuarios y asignar roles (Admin/Reclutador/Hiring Manager) para que cada persona acceda solo a lo que necesita. | Desbloquea el trabajo colaborativo y reduce riesgos de acceso. | 5 | — |
| US-02 | 2 | Carla (Reclutadora) | Como reclutadora, quiero crear y publicar una vacante con campos mínimos y responsables asignados para empezar a atraer y gestionar candidatos en un mismo lugar. | Inicia el funnel y ordena la operación desde el día 1. | 5 | US-01 |
| US-03 | 3 | Ana (Candidata) | Como candidata, quiero postularme desde un formulario simple con adjunto de CV y consentimiento para completar mi aplicación en pocos minutos. | Reduce fricción y aumenta conversión de postulaciones. | 5 | US-02 |
| US-04 | 4 | Carla (Reclutadora) | Como reclutadora, quiero ver el pipeline visual de una vacante y mover candidatos entre etapas para gestionar el proceso de punta a punta. | Hace visible el estado y acelera el avance del proceso. | 8 | US-02, US-03 |
| US-05 | 5 | Carla (Reclutadora) | Como reclutadora, quiero ver una lista de candidatos con búsqueda y filtros básicos para encontrar rápidamente a la persona correcta. | Ahorra tiempo operativo en volúmenes crecientes. | 5 | US-03 |
| US-06 | 6 | Diego (Hiring Manager) | Como hiring manager, quiero revisar la ficha 360° del candidato (CV, historial, notas) para evaluar en contexto y decidir más rápido. | Mejora calidad de decisión y colaboración. | 5 | US-05 |
| US-07 | 7 | Carla (Reclutadora) | Como reclutadora, quiero programar entrevistas con fecha/hora, modalidad y participantes para coordinar el proceso sin perder trazabilidad. | Ordena entrevistas y reduce idas y vueltas. | 5 | US-04, US-06 |
| US-08 | 8 | Diego (Hiring Manager) | Como hiring manager, quiero registrar feedback de entrevistas con puntuación y recomendación para tomar decisiones consistentes. | Estandariza evaluación y reduce sesgos/olvidos. | 5 | US-07 |
| US-09 | 9 | Carla (Reclutadora) | Como reclutadora, quiero registrar el estado de oferta y la decisión final (contratado/no contratado) para cerrar el proceso y mantener el embudo consistente. | Cierra el ciclo y habilita métricas reales. | 5 | US-08 |
| US-10 | 10 | Sofía (Admin RR. HH.) | Como admin de RR. HH., quiero ver un dashboard con métricas básicas (vacantes abiertas, candidatos por etapa, time-to-fill) para detectar cuellos de botella y rendir cuentas. | Visibilidad ejecutiva con bajo esfuerzo. | 8 | US-04, US-09 |

---

## Criterios de aceptación y notas (por historia)

### US-01 — Gestión de usuarios y roles
**CA:**
- Given que soy admin, When accedo a “Usuarios”, Then puedo invitar un usuario con nombre y email.
- Given que invito un usuario, When asigno un rol (Admin/Reclutador/Hiring Manager), Then el usuario ve solo menús/acciones permitidas.
- Given un usuario existente, When lo desactivo, Then ya no puede iniciar sesión.
- Given que no tengo permisos de admin, When intento acceder a “Usuarios”, Then veo acceso denegado.

**Notas de colaboración:**
- Definir con UX qué acciones son “mínimas” por rol en el MVP.
- QA: casos de permisos (lectura vs edición) por vacante/candidato.

---

### US-02 — Crear y publicar vacante
**CA:**
- Given que soy reclutadora, When creo una vacante con título, área, ubicación, tipo de contrato y seniority, Then puedo guardarla.
- Given una vacante creada, When la publico, Then queda en estado “Abierta” y es visible en listados según permisos.
- Given que faltan campos obligatorios, When intento guardar/publicar, Then veo mensajes claros por campo.
- Given una vacante abierta, When la pauso o cierro, Then deja de aceptar nuevas postulaciones y su estado se refleja en el listado.

**Notas de colaboración:**
- Alinear “campos mínimos” con negocio/compliance (p.ej., salario opcional).
- UX: validar el copy/estructura de la descripción para claridad.

---

### US-03 — Postulación pública (formulario + CV + consentimiento)
**CA:**
- Given que accedo a una vacante publicada, When abro el link de postulación, Then veo un formulario con campos mínimos (nombre, email, teléfono) y opción de adjuntar CV.
- Given que adjunto un archivo, When el tipo o tamaño no es válido, Then veo un error y no se adjunta.
- Given que completé los campos requeridos, When marco el consentimiento y envío, Then recibo confirmación en pantalla.
- Given que envío la postulación correctamente, When el sistema la procesa, Then se crea el candidato y queda en la primera etapa del pipeline de esa vacante.
- Given que no marco el consentimiento, When intento enviar, Then el sistema bloquea el envío y muestra el motivo.

**Notas de colaboración:**
- Compliance: texto y versión de consentimiento (LGPD/GDPR básico).
- QA: validaciones de email y adjuntos (PDF/DOCX).

---

### US-04 — Pipeline visual por vacante (kanban)
**CA:**
- Given que ingreso a una vacante, When abro “Pipeline”, Then veo columnas por etapa y tarjetas de candidatos.
- Given que arrastro un candidato a otra etapa, When suelto la tarjeta, Then la etapa se actualiza y queda registrado el cambio con fecha/hora.
- Given que no tengo permisos de edición, When intento mover una tarjeta, Then el sistema lo impide y muestra un mensaje.
- Given que un candidato se mueve de etapa, When reviso su historial, Then veo el registro del paso por etapas.

**Notas de colaboración:**
- UX: reglas de “drag & drop” vs acción alternativa (menú) para accesibilidad.
- QA: consistencia del conteo por columna y actualización al recargar.

---

### US-05 — Lista de candidatos + búsqueda y filtros básicos
**CA:**
- Given que accedo a “Candidatos”, When veo la lista, Then se muestran columnas mínimas (nombre, vacante, etapa, última actualización).
- Given que ingreso texto (nombre/email/teléfono), When ejecuto la búsqueda, Then veo solo candidatos coincidentes.
- Given que aplico filtros (vacante, etapa, tags, estado, fecha), When confirmo, Then la lista se actualiza con los criterios combinados.
- Given muchos resultados, When navego páginas, Then la paginación mantiene filtros/búsqueda.

**Notas de colaboración:**
- Definir cuáles filtros son “must” (para no sobredimensionar el MVP).
- QA: pruebas de combinaciones de filtros y estados vacíos.

---

### US-06 — Ficha 360° del candidato (contexto completo)
**CA:**
- Given que abro un candidato desde la lista/pipeline, When entro a su ficha, Then veo datos de contacto, adjuntos (CV) y vacante(s) asociada(s).
- Given que existe historial de etapas/entrevistas, When veo el timeline, Then aparece ordenado por fecha con eventos relevantes.
- Given que agrego una nota interna, When guardo, Then la nota queda visible para el equipo con autor y timestamp.
- Given que marco “no contactar”, When intento enviar una comunicación desde el ATS, Then el sistema advierte/bloquea según política del MVP.

**Notas de colaboración:**
- UX: jerarquía de la ficha (qué se ve “arriba” para decisión rápida).
- Definir alcance de “no contactar” en MVP (bloqueo duro vs advertencia).

---

### US-07 — Programación de entrevistas
**CA:**
- Given que estoy en una aplicación de candidato, When creo una entrevista, Then puedo definir fecha/hora, modalidad (online/presencial), tipo y participantes internos.
- Given que una entrevista está programada, When la edito o cancelo, Then el estado se actualiza y queda trazabilidad.
- Given que entro a la vacante/candidato, When consulto entrevistas, Then veo próximas y pasadas con su estado.

**Notas de colaboración:**
- Decidir con UX si la “lista de próximas entrevistas” vive a nivel vacante o global.
- QA: validación de rangos horarios y estados (SCHEDULED/COMPLETED/CANCELLED).

---

### US-08 — Feedback de entrevistas (scorecard simple)
**CA:**
- Given que participé de una entrevista, When abro el formulario de feedback, Then puedo ingresar puntuación, recomendación y comentario.
- Given que envío feedback, When guardo, Then queda asociado a la entrevista con autor y fecha.
- Given que existe feedback de varios entrevistadores, When veo el candidato, Then se muestra una vista consolidada para decisión.

**Notas de colaboración:**
- Alinear escala de puntuación y opciones de recomendación con Hiring Managers.
- QA: permisos (solo participantes pueden enviar feedback).

---

### US-09 — Oferta y decisión final (Contratado / No contratado)
**CA:**
- Given que un candidato llega a “Oferta”, When registro el estado (enviada/aceptada/rechazada), Then queda reflejado en la aplicación.
- Given que tomo una decisión final, When marco “Contratado” o “No contratado”, Then la aplicación se cierra y (si aplica) se solicita un motivo.
- Given que la aplicación se cierra, When vuelvo al pipeline, Then el candidato aparece en la etapa terminal correspondiente.
- Given que una vacante se cierra, When intento cambiar un candidato a etapa intermedia, Then el sistema lo impide o advierte según reglas del MVP.

**Notas de colaboración:**
- Definir lista mínima de motivos de rechazo (libre vs predefinida).
- QA: estados finales y reglas de transición.

---

### US-10 — Dashboard y reportes básicos
**CA:**
- Given que soy admin/reclutadora, When abro el dashboard, Then veo vacantes abiertas/pausadas/cerradas.
- Given vacantes con candidatos, When veo el embudo, Then se muestran candidatos por etapa.
- Given una vacante cerrada por contratación, When consulto su time-to-fill, Then se calcula desde apertura hasta decisión final.
- Given que no tengo permisos para una vacante, When veo el dashboard, Then no se incluyen datos fuera de mi acceso.

**Notas de colaboración:**
- Definir período por defecto y filtros mínimos (p.ej., últimos 30 días).
- QA: consistencia de métricas vs datos en pipeline.

---

## Resumen final

### Mapa de flujo cubierto (etapas del funnel)
- **Publicación:** US-02  
- **Postulaciones:** US-03  
- **Selección y gestión:** US-04, US-05, US-06  
- **Entrevistas:** US-07, US-08  
- **Decisión + Oferta:** US-09  
- **Visibilidad y control:** US-01 (permisos), US-10 (métricas)

### Riesgos / Asunciones (máx. 5)
1. **Adopción por Hiring Managers:** si la UX de ficha/feedback no es ultra simple, la colaboración se cae.
2. **Calidad de datos:** si los usuarios no mueven etapas o no cierran decisiones, las métricas del dashboard serán poco confiables.
3. **Compliance mínimo:** el texto/flujo de consentimiento debe ser correcto para evitar riesgos reputacionales/legales.
4. **Volumen moderado:** se asume que búsqueda y paginación “básicas” soportan el volumen estimado de pymes (sin búsqueda avanzada).
5. **Scope control:** entrevistas sin integración de calendario (por ahora) requiere buena claridad del estado y notificaciones internas mínimas.

### Próximos incrementos sugeridos (post-MVP)
1. Captura de candidatos **vía email** (inbox por tenant/vacante) para reducir carga manual.
2. Integración con **Google/Microsoft Calendar** para invitaciones y sincronización.
3. **Plantillas de email** editables + automatizaciones simples (recordatorios/rechazos).
4. **Página de carreras** y listado público de vacantes.
5. **Búsqueda avanzada** (keywords en CV/notas) + vistas guardadas.




# ChatGPT 5.2
# Prompt generado con GPT Metaprompt

Generado el 2025-12-12.

## Prompt original

```text
<Inputs> <DISEÑO_MVP> {$DISEÑO_MVP} </DISEÑO_MVP>

<PERSONAS_Y_CONTEXTO_OPCIONAL>
{$PERSONAS_Y_CONTEXTO_OPCIONAL}
</PERSONAS_Y_CONTEXTO_OPCIONAL>
</Inputs>

<Instructions Structure> 1) Leer DISEÑO_MVP (y PERSONAS_Y_CONTEXTO_OPCIONAL si existe) y extraer: módulos/funciones clave, flujos principales, usuarios involucrados y límites del MVP. 2) Definir 3–5 personas “mínimas” para un ATS (si no vienen dadas) y mapear necesidades. 3) Proponer 10 user stories “principales” para el MVP, pequeñas y entregables en un sprint. 4) Priorizar (P0–P2 o MoSCoW) según valor usuario/negocio y dependencias. 5) Para cada historia: criterios de aceptación (sin implementación), preguntas para alinear con el equipo, y estimación (justificación antes del número). 6) Entregar en una tabla de backlog, ordenada por prioridad. </Instructions Structure> <Instructions> Actúa como Product Owner senior experto en ATS (Applicant Tracking System) habiendo trabajado en plataformas líderes del mercado.

Usa DISEÑO_MVP como fuente de verdad para definir el alcance del MVP. Si PERSONAS_Y_CONTEXTO_OPCIONAL está vacío o incompleto, asume un ATS B2B típico y define tú las personas mínimas (por ejemplo: Reclutador/a, Hiring Manager, Admin de RRHH, Candidato/a —solo si aplica al diseño—).

Objetivo

Generar un backlog de producto con 10 user stories principales para el MVP.

Reglas de redacción (obligatorias)

Escribe cada historia en formato: “Como [tipo de usuario/persona], quiero [acción] para [beneficio]”.

Enfócate en el usuario final (no en tareas internas ni en implementación).

Evita detalles técnicos, arquitectura, bases de datos, endpoints, UI pixel-perfect, etc.

Mantén las historias pequeñas y razonablemente entregables en un sprint. Si una funcionalidad es grande, divídela en una historia MVP + una mejora.

Prioriza por valor (usuario y negocio) y por dependencias lógicas.

Incluye criterios de aceptación orientados a comportamiento y resultados, no a “cómo construirlo”.

Fomenta colaboración: agrega preguntas abiertas por historia para conversar con el equipo y stakeholders.

Estimación

Estima esfuerzo con Story Points (1, 2, 3, 5, 8, 13).

Primero escribe una justificación breve del esfuerzo (1–2 líneas) y después el número de puntos.

Salida (formato)

Entrega una tabla ordenada por prioridad con estas columnas:

ID

Persona

User Story

Valor (por qué importa)

Prioridad (P0/P1/P2 o Must/Should/Could)

Criterios de aceptación (3–6 bullets, estilo Given/When/Then o bullets verificables)

Preguntas para refinamiento (1–3 bullets)

Justificación de esfuerzo

Estimación (SP)

Cobertura mínima sugerida (ajústala al DISEÑO_MVP)

Procura que las 10 historias cubran, si aplica al diseño: creación/publicación de vacantes, pipeline/etapas, gestión de candidatos, evaluaciones/feedback, colaboración, comunicación básica, búsqueda/filtrado, permisos/roles, reportes mínimos, y configuración esencial del ATS.

Genera exactamente 10 historias. No añadas épicas extensas ni más de 10 items.
</Instructions>
```

## Respuesta generada

Basado en el **DISEÑO_MVP** provisto para LTI ATS fileciteturn0file0, el MVP cubre el flujo **crear vacante → recibir/crear candidatos → gestionar pipeline → coordinar entrevistas + feedback → comunicar estado → medir resultados**, con usuarios internos (Admin/Recruiter/Hiring Manager) y candidatos externos (solo formulario público). Quedan fuera del MVP (por ahora): multiposting, integraciones email/calendario, portal del candidato, automatizaciones y parsing CV.

### Personas mínimas (para el MVP)
- **Admin RRHH (Admin Tenant):** alta de usuarios/roles, control básico de acceso y configuración mínima.
- **Recruiter:** crea vacantes, gestiona pipeline, candidatos, entrevistas, feedback, comunicación.
- **Hiring Manager:** revisa candidatos de sus vacantes, participa en entrevistas, deja feedback, decide.
- **Candidato/a:** completa formulario público, adjunta CV, da consentimiento y recibe confirmación.

---

## Backlog MVP (10 user stories)

| ID | Persona | User Story | Valor (por qué importa) | Prioridad | Criterios de aceptación | Preguntas para refinamiento | Justificación de esfuerzo | Estimación (SP) |
|---|---|---|---|---|---|---|---|---|
| US-01 | Admin RRHH | Como **Admin RRHH**, quiero **crear/invitar usuarios y asignar roles** para **controlar quién puede acceder y qué puede hacer en el ATS**. | Habilita el uso real del sistema por equipos (seguridad y operación). | **P0** | - Dado que soy Admin, cuando creo/invito un usuario, entonces queda asociado a mi empresa/tenant.<br>- Cuando asigno un rol (Admin/Recruiter/Hiring Manager), entonces el usuario ve solo lo permitido.<br>- Cuando desactivo un usuario, entonces no puede acceder ni operar en el sistema.<br>- Cuando un Hiring Manager entra, entonces ve solo vacantes/candidatos donde participa. | - ¿El alta será por “invitación” o creación directa?<br>- ¿Qué reglas mínimas de visibilidad aplican a Hiring Managers?<br>- ¿Habrá roles secundarios (observador)? | Implica flujos completos de alta/gestión y reglas claras de acceso por rol. | **5** |
| US-02 | Recruiter | Como **Recruiter**, quiero **crear y administrar vacantes (editar/pausar/cerrar) y asignar responsables** para **organizar el trabajo y asegurar ownership del proceso**. | Sin vacantes operables no hay pipeline ni reclutamiento trazable. | **P0** | - Cuando creo una vacante con campos mínimos, entonces aparece como “Abierta”.<br>- Cuando edito una vacante, entonces los cambios se reflejan en su detalle y listados.<br>- Cuando pauso/cierro, entonces cambia el estado y se refleja en listados/métricas.<br>- Cuando asigno recruiter y hiring manager, entonces la vacante queda vinculada a esos responsables. | - ¿Campos obligatorios finales (ej. rango salarial opcional)?<br>- ¿Puede haber más de un hiring manager?<br>- ¿Qué significa “pausada” para el formulario público? | CRUD + estados + asignaciones: alcance medio pero esencial y acotado. | **5** |
| US-03 | Recruiter | Como **Recruiter**, quiero **ver el pipeline de una vacante y mover candidatos entre etapas** para **gestionar el proceso de selección de forma visual y ordenada**. | Reemplaza Excel y da visibilidad del embudo en tiempo real. | **P0** | - Dado un pipeline estándar, cuando entro a una vacante, entonces veo candidatos agrupados por etapa.<br>- Cuando muevo un candidato a otra etapa, entonces su etapa actual se actualiza inmediatamente.<br>- Cuando un candidato cambia de etapa, entonces queda registro de fecha/hora del cambio.<br>- Cuando un candidato llega a etapa final (Contratado/No contratado), entonces queda marcado como tal. | - ¿Qué etapas exactas trae el pipeline “por defecto”?<br>- ¿Se permite revertir cambios de etapa?<br>- ¿Rechazo requiere motivo obligatorio? | Tablero + movimientos + trazabilidad por etapa: comportamiento clave y con varios casos. | **8** |
| US-04 | Candidato/a | Como **Candidato/a**, quiero **postularme desde un formulario web y adjuntar mi CV** para **enviar mi candidatura de forma simple y recibir confirmación**. | Principal canal de entrada; mejora experiencia y reduce carga manual. | **P0** | - Dado un link de vacante, cuando completo campos requeridos, entonces puedo enviar la postulación.<br>- Cuando adjunto un CV válido, entonces queda asociado a mi postulación.<br>- Cuando marco consentimiento y envío, entonces se crea mi candidatura en la etapa inicial.<br>- Cuando envío correctamente, entonces veo confirmación y recibo un email de recepción. | - ¿CV es obligatorio para todas las vacantes?<br>- ¿Campos extra por vacante (preguntas knockout) en MVP o después?<br>- ¿Idioma único (es-AR) en esta fase? | Formulario público + validaciones + adjuntos + confirmación: amplio pero “core”. | **8** |
| US-05 | Recruiter | Como **Recruiter**, quiero **ver una ficha 360° del candidato con CV/adjuntos, notas y etiquetas** para **tomar decisiones con toda la información centralizada**. | Reduce pérdida de info, habilita colaboración y consistencia. | **P0** | - Cuando abro un candidato, entonces veo datos de contacto, CV/adjuntos y procesos asociados.<br>- Cuando agrego una nota interna, entonces queda visible para el equipo con autor y fecha.<br>- Cuando agrego/quito etiquetas, entonces puedo clasificar candidatos para búsquedas futuras.<br>- Cuando marco “no contactar”, entonces el candidato queda señalado claramente en su ficha.<br>- Cuando se solicita eliminación/anonimización, entonces existe una acción para retirar datos personales manteniendo métricas agregadas. | - ¿Qué eventos mínimos van al “timeline” en MVP (etapas, emails, entrevistas)?<br>- ¿Quién puede ver/crear notas (Hiring Manager también)?<br>- ¿Qué significa “anonimizar” a nivel de UX? | Varias sub-capacidades en una vista clave; requiere coherencia de permisos y estados. | **8** |
| US-06 | Recruiter | Como **Recruiter**, quiero **buscar y filtrar candidatos por texto y criterios básicos** para **encontrarlos rápido y retomar trabajo sin fricción**. | Acelera operación diaria y evita “perder” candidatos. | **P0** | - Cuando busco por nombre/email/teléfono, entonces veo resultados relevantes.<br>- Cuando filtro por vacante, etapa, tags, estado y fecha, entonces la lista se actualiza según criterios.<br>- Cuando combino búsqueda + filtros, entonces el resultado respeta ambos.<br>- Si hay muchos resultados, entonces puedo paginar sin perder el filtro aplicado. | - ¿Qué filtros son indispensables en MVP vs “nice to have”?<br>- ¿Se necesita ordenar por “última actualización”? | Alcance claro con criterios definidos; riesgo medio por combinaciones, pero acotado. | **5** |
| US-07 | Recruiter | Como **Recruiter**, quiero **cargar candidatos manualmente o desde CVs recibidos por correo** para **incorporar referidos y postulaciones sin formulario**. | Cubre realidad LATAM: referidos + CV por email, reduce trabajo repetitivo. | **P1** | - Cuando creo un candidato manualmente, entonces puedo asociarlo a una vacante o al pool general.<br>- Cuando ingreso un candidato manual, entonces puedo adjuntar CV y definir fuente (ej. referido).<br>- Cuando llega un CV por correo a una dirección definida, entonces se crea un candidato y queda en etapa inicial (según vacante o bandeja general).<br>- Si el email/CV no cumple requisitos, entonces queda registrado como “no procesado” con motivo visible para el recruiter. | - ¿Habrá email por vacante, general, o ambos?<br>- ¿Cómo se decide la vacante objetivo cuando entra por email?<br>- ¿Cómo evitamos duplicados (mismo email)? | Dos canales de entrada + manejo de errores/dobles; esfuerzo medio. | **5** |
| US-08 | Recruiter / Hiring Manager | Como **Recruiter/Hiring Manager**, quiero **programar entrevistas y registrar feedback** para **coordinar al equipo y decidir con evidencia**. | Evita caos de agendas sueltas y captura señales de decisión. | **P1** | - Cuando creo una entrevista, entonces puedo definir fecha/hora, modalidad, tipo y participantes internos.<br>- Cuando consulto un candidato, entonces veo entrevistas próximas y realizadas relacionadas.<br>- Cuando un entrevistador completa feedback (puntuación, recomendación, comentario), entonces queda asociado a la entrevista.<br>- Cuando reviso el candidato, entonces veo feedback consolidado por entrevista (quién respondió y qué recomendó). | - ¿Se requiere bloquear edición del feedback luego de enviado?<br>- ¿Quién puede ver feedback (todos los roles o solo recruiter+HM)?<br>- ¿Estados mínimos de entrevista (programada/completada/cancelada)? | Combina coordinación + captura estructurada; varias pantallas/estados. | **8** |
| US-09 | Recruiter | Como **Recruiter**, quiero **enviar emails al candidato usando plantillas y ver el historial** para **comunicar avances consistentemente y no perder conversaciones**. | Mejora experiencia del candidato y reduce trabajo manual. | **P1** | - Cuando elijo una plantilla (confirmación, invitación, recordatorio, rechazo), entonces se precompleta asunto y cuerpo editable.<br>- Cuando envío un email desde la ficha, entonces queda registrado en el historial del candidato (con estado enviado/fallido).<br>- Cuando un candidato aplica, entonces se envía confirmación usando una plantilla definida.<br>- Puedo ver todos los mensajes enviados asociados al candidato y (si aplica) a la vacante. | - ¿Plantillas globales por tenant o también por vacante?<br>- ¿Qué placeholders mínimos necesitamos (nombre, vacante, fecha)?<br>- ¿Necesitamos “from” por empresa/área en MVP? | Plantillas + envío + trazabilidad: valor alto y alcance medio (sin integraciones avanzadas). | **5** |
| US-10 | Admin RRHH / Recruiter | Como **Admin RRHH/Recruiter**, quiero **ver un dashboard con métricas básicas del proceso** para **detectar cuellos de botella y reportar resultados**. | Da visibilidad a dirección y permite mejorar el funnel. | **P2** | - Cuando entro al dashboard, entonces veo vacantes abiertas/pausadas/cerradas.<br>- Veo candidatos por etapa (embudo) para un período configurable (mínimo: últimas semanas/mes).<br>- Veo contrataciones por período y tiempo medio de cobertura por vacante.<br>- Las métricas reflejan los movimientos reales del pipeline y estados finales. | - ¿Métricas mínimas “no negociables” para MVP?<br>- ¿Se necesita exportación (CSV) en MVP o después? | Agregaciones y definiciones de métricas requieren alineación, pero el set es acotado. | **5** |

Si querés, en el próximo paso puedo convertir este backlog en **épicas + slices por sprint (8 semanas)** manteniendo exactamente estas 10 historias como “top backlog” y proponiendo un orden de entrega Sprint 1–4.


## Ranking Prompts

🥇 GPT Lyra (mejor “backlog entregable”)
Porque te fuerza una salida muy concreta: prioridad 1–10 sin empates, SP acotados, Given/When/Then, “notas de colaboración”, y además pide resumen final (mapa de flujo, riesgos, próximos incrementos). Eso reduce muchísimo la ambigüedad y hace que el modelo no “improvise” el formato. 

🥈 GPT Metaprompt (mejor “calidad + control + refinamiento”)
Es más fuerte como plantilla de trabajo porque: (a) obliga a leer DISEÑO_MVP y extraer alcance antes de escribir, (b) exige preguntas por historia y justificación antes del SP, y (c) pide explícitamente tabla con columnas definidas + “genera exactamente 10 historias”. Es ideal si querés consistencia sprint tras sprint. 

🥉 Prompt estructurado “manual” (bueno, pero menos rígido)
Mejora al simple porque define rol + reglas (user-centric, formato de historia, priorizar/estimar, AC), pero no “cierra” tanto el esquema de salida (tabla, orden exacto, escalas estrictas), entonces el resultado puede variar más entre corridas.

🚩 Prompt simple (peor “control de calidad”)
Es demasiado abierto (“genera 10 user stories basado en la documentación”), no fija formato/escala/orden, y por eso tiende a producir algo “razonable” pero menos consistente (por ejemplo, esfuerzo “M/S” en vez de SP y menor estandarización). 


### Por qué Lyra fue más efectivo 

Porque hace 4 cosas que suben la calidad de forma directa:

Reduce grados de libertad con un output contract (tabla + columnas + CA + notas + resumen). 

Prioriza el funnel core explícitamente (publicación → postulación → selección → entrevistas → decisión → oferta), evitando que se “cuelen” features laterales. 

Estandariza tamaño/estimación (SP en escala cerrada). 

Obliga a criterios verificables Given/When/Then, que mejora mucho la utilidad para dev/QA. 

Y además, el propio output resultante trae el cierre que ayuda a roadmap (flujo cubierto, riesgos, próximos incrementos). 


# Prompt del usuario + Respuesta (Plan accionable: US-01 / US-02)

## Prompt del usuario

```text
Actua como Agile Coach + Product Owner + Tech Lead. Tu tarea es transformar un backlog en un plan de entrega accionable con tickets exhaustivos y estimaciones de puntos.

Contexto

De las historias de usuario US-01 y US-02  con su prioridad y factores (valor, esfuerzo percibido, riesgo, dependencia, fecha límite). Si algún dato falta, aplica los supuestos por defecto.

### US-01 — Gestión de usuarios y roles
**CA:**
- Given que soy admin, When accedo a “Usuarios”, Then puedo invitar un usuario con nombre y email.
- Given que invito un usuario, When asigno un rol (Admin/Reclutador/Hiring Manager), Then el usuario ve solo menús/acciones permitidas.
- Given un usuario existente, When lo desactivo, Then ya no puede iniciar sesión.
- Given que no tengo permisos de admin, When intento acceder a “Usuarios”, Then veo acceso denegado.

**Notas de colaboración:**
- Definir con UX qué acciones son “mínimas” por rol en el MVP.
- QA: casos de permisos (lectura vs edición) por vacante/candidato.

---

### US-02 — Crear y publicar vacante
**CA:**
- Given que soy reclutadora, When creo una vacante con título, área, ubicación, tipo de contrato y seniority, Then puedo guardarla.
- Given una vacante creada, When la publico, Then queda en estado “Abierta” y es visible en listados según permisos.
- Given que faltan campos obligatorios, When intento guardar/publicar, Then veo mensajes claros por campo.
- Given una vacante abierta, When la pauso o cierro, Then deja de aceptar nuevas postulaciones y su estado se refleja en el listado.

**Notas de colaboración:**
- Alinear “campos mínimos” con negocio/compliance (p.ej., salario opcional).
- UX: validar el copy/estructura de la descripción para claridad.

---

Objetivo

Descomponer el backlog en todos los tickets necesarios (Épica → Feature → Historia → Tarea → Subtarea).

Estimar cada elemento en Story Points (escala Fibonacci: 0.5, 1, 2, 3, 5, 8, 13, 20).

Justificar cada estimación con 1–2 frases claras.

Señalar dependencias, riesgos y ruta crítica.

Entregar un resumen por épica y una propuesta de reparto por sprints (si no hay velocidad, asume 25 SP/sprint y acláralo).

Entradas que te pegaré

Una tabla Markdown o CSV con columnas como: ID, Título, Descripción, Prioridad, Valor, Riesgo, Dependencias, Deadline (opcional).

Si no existieran todas, usa tus reglas de suposición.

Reglas de descomposición

Épicas: objetivos amplios; no se estiman, sólo agregan puntos de sus hijos.

Features: capacidades entregables; sí se estiman si tienen trabajo propio.

Historias: formato “Como [rol], quiero [capacidad] para [beneficio]”.

Tareas: trabajo técnico necesario (BE, FE, QA, DevOps, Data, Seguridad).

Subtareas: pasos concretos (p. ej., “crear endpoint”, “tests unitarios”).

Divide historias mayores de 8 SP hasta quedar ≤5–8 SP por historia; tareas de más de 1 día se trocean.

Criterios de estimación (pondera 1–5)

Complejidad técnica

Volumen de trabajo

Dependencias/Coordinación

Incertidumbre/Riesgo

Mapea la suma a Fibonacci (p. ej., 3–4→2 SP, 5–6→3 SP, 7–8→5 SP, 9–10→8 SP, 11–12→13 SP, >12→20 SP) y explica el motivo.

Supuestos por defecto (si faltan datos)

Velocidad del equipo: 25 SP/sprint de 2 semanas.

Definición de Hecho (DoD): code review, pruebas unitarias ≥80% cobertura, pruebas funcionales, documentación, despliegue en staging, criterios de aceptación verificados.

Priorización: usa RICE si no hay prioridad (Reach=1000, Impact=3, Confidence=0.8, Effort=SP estimado).

Riesgos: clasifica en Bajo/Medio/Alto y propone mitigación.

Formato de salida (en este orden)

Tabla de tickets (Markdown) con columnas:

ID Padre | ID | Tipo (Epic/Feature/Story/Task/Subtask) | Título | Descripción breve | Dependencias | Prioridad | Riesgo | Story Points | Justificación | Criterios de aceptación (bullets) | DoD (checklist) | Área (BE/FE/QA/DevOps/Data/Sec) | Estado inicial (To Do)

Resumen por épica: SP totales, nº historias, riesgos clave, ruta crítica.

Plan de sprints (tabla): Sprint #, SP planificados, items incluidos, riesgo de sobrecarga (B/M/A).

Export JSON de los tickets (estructura jerárquica) para importar en Jira/Linear (keys: parentId,id,type,title,desc,deps,priority,risk,sp,area,ac,DoD,status).

Listado de supuestos aplicados y pendientes de aclarar.

Estilo y validaciones

Sé conciso, accionable y consistente.

Valida que no haya ciclos de dependencias; márcalos si los detectas.

Marca bloqueos (blocked) si depende de un hito externo.

Si una historia carece de criterios de aceptación, genéralos tú (3–5 bullets, testables).

Usa idioma: español.

```

---

## Respuesta

A continuación transformo **US-01 + US-02** en un **plan accionable** (Épica → Feature → Historia → Tarea → Subtarea), con **estimaciones Fibonacci** y **ruta crítica**.

**Supuestos por defecto aplicados (porque faltan datos):**
- **Velocidad**: 25 SP por sprint (2 semanas).
- **Auth ya existe** (login básico), y aquí implementamos **gestión de usuarios/roles + permisos de UI/API**.
- **Deadline**: no informado → asumo “listo para demo MVP” al final de **Sprint 2**.
- **DoD** común: code review, tests unitarios ≥80% en módulos tocados, pruebas funcionales, documentación mínima, deploy a staging, AC verificados.

---

## Tabla de tickets (Markdown)

> **Regla de conteo SP:** Para evitar doble conteo, los **SP de épicas/features = —**. Los **SP “oficiales” están en Historias**. Tasks/Subtasks llevan SP “operativos” (para ejecución), pero **no se suman** para capacidad del sprint (opcional, útil si trabajás con tasks estimadas).

| ID Padre | ID | Tipo | Título | Descripción breve | Dependencias | Prioridad | Riesgo | Story Points | Justificación | Criterios de aceptación | DoD | Área | Estado |
|---|---|---|---|---|---|---|---|---:|---|---|---|---|---|
| — | E-ACC | Epic | Acceso y administración | Usuarios, roles y permisos MVP | — | Alta | Medio | — | — | — | — | — | To Do |
| E-ACC | F-ACC-USER | Feature | Gestión de usuarios | Invitar, asignar roles, desactivar | — | Alta | Medio | — | Alcance claro, entrega incremental | — | — | BE/FE/QA/Sec | To Do |
| F-ACC-USER | S-US01-A | Story | Invitar usuario | Como admin, invitar usuario con nombre+email | — | Alta | Medio | 5 | CRUD + flujo de invitación + validaciones; coordinación FE/BE | • Admin puede invitar con nombre+email • Mensaje de éxito/fracaso claro • No permite emails inválidos/duplicados | ✅CR ✅Unit ✅Func ✅Doc ✅Staging ✅AC | BE/FE/QA | To Do |
| S-US01-A | T-US01-A-BE | Task | API invitar usuario | Endpoint + persistencia + validaciones | — | Alta | Medio | 2 | Lógica backend moderada, validaciones y manejo de errores | — | ✅CR ✅Unit ✅Staging | BE | To Do |
| T-US01-A-BE | ST-US01-A-BE1 | Subtask | Endpoint POST /users/invite | Crea invitación/usuario pendiente | — | Alta | Medio | 1 | Endpoint simple con validación | — | ✅Unit ✅CR | BE | To Do |
| T-US01-A-BE | ST-US01-A-BE2 | Subtask | Validaciones + errores | Email único, formato, campos requeridos | — | Alta | Medio | 1 | Casuística típica en MVP | — | ✅Unit ✅CR | BE | To Do |
| S-US01-A | T-US01-A-FE | Task | UI Usuarios: invitar | Pantalla/Modal + validaciones | — | Alta | Medio | 2 | Formularios + estados de carga + manejo errores | — | ✅CR ✅Func ✅Staging | FE | To Do |
| T-US01-A-FE | ST-US01-A-FE1 | Subtask | Modal “Invitar usuario” | Nombre, email, rol inicial (opcional) | — | Alta | Medio | 1 | UI estándar | — | ✅Func ✅CR | FE | To Do |
| T-US01-A-FE | ST-US01-A-FE2 | Subtask | Estados UI | loading/success/error + mensajes | — | Alta | Medio | 1 | Reduce retrabajo QA | — | ✅Func ✅CR | FE | To Do |
| S-US01-A | T-US01-A-QA | Task | Casos QA invitación | Happy path + errores + permisos | — | Alta | Medio | 1 | Cobertura funcional básica | — | ✅Func ✅AC | QA | To Do |
| F-ACC-USER | S-US01-B | Story | Asignar roles + permisos | Como admin, asignar rol y restringir menús/acciones | S-US01-A | Alta | Alto | 5 | Alto riesgo si falla (seguridad); coordina BE+FE | • Admin asigna rol • UI muestra solo acciones permitidas • API bloquea acciones no permitidas | ✅CR ✅Unit ✅Sec ✅Func ✅Doc ✅Staging ✅AC | BE/FE/Sec/QA | To Do |
| S-US01-B | T-US01-B-BE | Task | RBAC en API | Middleware/guards por rol | — | Alta | Alto | 2 | Complejidad media, impacto transversal | — | ✅Unit ✅CR ✅Sec | BE/Sec | To Do |
| T-US01-B-BE | ST-US01-B-BE1 | Subtask | Definir matriz permisos MVP | Acciones mínimas por rol (UX+PO) | — | Alta | Alto | 1 | Reduce ambigüedad y retrabajo | — | ✅Doc ✅AC | Sec/PO | To Do |
| T-US01-B-BE | ST-US01-B-BE2 | Subtask | Guards por rol | Reglas en endpoints (deny-by-default) | ST-US01-B-BE1 | Alta | Alto | 1 | Seguridad esencial | — | ✅Unit ✅CR | BE/Sec | To Do |
| S-US01-B | T-US01-B-FE | Task | RBAC en UI | Menús/acciones visibles según rol | ST-US01-B-BE1 | Alta | Medio | 2 | Trabajo moderado, evita confusión | — | ✅Func ✅CR | FE | To Do |
| T-US01-B-FE | ST-US01-B-FE1 | Subtask | Route guard “Usuarios” | Solo Admin ve la sección | — | Alta | Medio | 1 | Protección UI | — | ✅Func ✅CR | FE | To Do |
| T-US01-B-FE | ST-US01-B-FE2 | Subtask | Ocultar/disabled acciones | Botones según permisos | — | Alta | Medio | 1 | Reduce errores de uso | — | ✅Func ✅CR | FE | To Do |
| S-US01-B | T-US01-B-QA | Task | Matriz permisos QA | Lectura vs edición por rol | ST-US01-B-BE2 | Alta | Alto | 1 | Previene regresiones de seguridad | — | ✅Func ✅AC | QA | To Do |
| F-ACC-USER | S-US01-C | Story | Desactivar usuario | Como admin, desactivar usuario para bloquear login | S-US01-A | Alta | Medio | 3 | CRUD simple + verificación de login/bloqueo | • Admin puede desactivar • Usuario desactivado no accede • Estado visible en listado | ✅CR ✅Unit ✅Func ✅Staging ✅AC | BE/FE/QA | To Do |
| F-ACC-USER | S-US01-D | Story | Acceso denegado a “Usuarios” | Como no-admin, ver “acceso denegado” | S-US01-B | Alta | Bajo | 2 | Guard UI/API + mensaje consistente | • No-admin no accede • Mensaje claro • No filtra datos | ✅CR ✅Unit ✅Func ✅Staging ✅AC | FE/BE/QA | To Do |
| — | E-JOBS | Epic | Vacantes (Requisiciones) | Crear, publicar y gestionar estado | E-ACC | Alta | Medio | — | — | — | — | — | To Do |
| E-JOBS | F-JOBS-CORE | Feature | Vacante core | Draft + publicación + estados | S-US01-B | Alta | Medio | — | Depende de permisos (Recruiter/HM) | — | — | BE/FE/QA | To Do |
| F-JOBS-CORE | S-US02-A | Story | Crear vacante (draft) | Como reclutadora, crear vacante con campos mínimos | S-US01-B | Alta | Medio | 5 | CRUD + validaciones + permisos por rol | • Guarda vacante con campos requeridos • Errores por campo • Visible según permisos | ✅CR ✅Unit ✅Func ✅Doc ✅Staging ✅AC | BE/FE/QA | To Do |
| F-JOBS-CORE | S-US02-B | Story | Publicar vacante | Como reclutadora, publicar para dejarla “Abierta” | S-US02-A | Alta | Bajo | 3 | Cambio de estado y visibilidad en listados | • Publicar cambia a “Abierta” • Visible en listados según permisos • Confirmación clara | ✅CR ✅Unit ✅Func ✅Staging ✅AC | BE/FE/QA | To Do |
| F-JOBS-CORE | S-US02-C | Story | Pausar/Cerrar vacante | Como reclutadora, pausar/cerrar y bloquear nuevas postulaciones | S-US02-B | Alta | Alto | 5 | Estado afecta funnel; riesgo alto si se rompe bloqueo | • Pausar/cerrar refleja estado • No acepta nuevas postulaciones • Se ve en listado | ✅CR ✅Unit ✅Func ✅Sec ✅Staging ✅AC | BE/FE/QA/Sec | To Do |
| F-JOBS-CORE | S-US02-D | Story | Listado de vacantes | Como reclutadora, ver listado + filtro por estado | S-US02-A | Alta | Bajo | 3 | Lectura + filtro simple + permisos | • Lista muestra estado • Filtro por estado funciona • Respeta permisos | ✅CR ✅Unit ✅Func ✅Staging ✅AC | BE/FE/QA | To Do |

---

## Resumen por épica

### Épica E-ACC — Acceso y administración
- **SP (solo historias):** 15 SP
- **# historias:** 4
- **Riesgos clave:** permisos mal definidos, inconsistencias UI vs API, retrabajo si UX no define matriz mínima.
- **Ruta crítica:** S-US01-B (RBAC) bloquea Vacantes.

### Épica E-JOBS — Vacantes
- **SP (solo historias):** 16 SP
- **# historias:** 4
- **Riesgos clave:** estados y reglas de transición; bloqueo de postulaciones al cerrar.
- **Ruta crítica:** S-US02-A → S-US02-B → S-US02-C

**Total (solo historias): 31 SP**

---

## Plan de sprints (25 SP/sprint)

| Sprint | SP planificados | Items incluidos | Riesgo sobrecarga |
|---:|---:|---|---|
| 1 | 23 | S-US01-A, S-US01-B, S-US01-D, S-US02-A, S-US02-B, S-US02-D | Medio |
| 2 | 8 | S-US01-C, S-US02-C | Bajo |

---

## Pendientes de aclarar
1) Matriz de permisos MVP (Recruiter vs Hiring Manager).  
2) Modelo de invitación (propio vs proveedor).  
3) Campos mínimos de vacante y legales por país.

# Prompt 
Quiero que tengas en cuenta tambien en backlog que el proyecto es desde 0 y no se creo nada de infrastructuro. adjuto el diseño

# Backlog completo y detallado (tickets actualizados)

**Proyecto desde cero:** SAM + Dominio (Route53+TLS) + SES custom

**DoD común:** ✅CR; ✅Unit (≥80% módulos tocados); ✅Func; ✅Doc mínima; ✅Staging; ✅AC verificados

---

## Tabla completa

> Nota: SP de Épicas/Features = — (suman sus hijos). Tasks/Subtasks tienen SP operativos.



| ID Padre | ID | Tipo | Título | Descripción breve | Dependencias | Prioridad | Riesgo | Story Points | Justificación | Criterios de aceptación | DoD | Área | Estado |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| — | E-FOUND | Epic | Foundation & Infra (SAM) | Infra y entrega desde 0 (dev/staging), dominio y base operativa | — | Alta | Alto | — | — | — | — | DevOps/Sec/BE/FE | To Do |
| E-FOUND | F-SAM | Feature | SAM baseline | Estructura SAM + CI/CD + config/secretos | — | Alta | Alto | — | Bloqueante para todo despliegue | — | — | DevOps/Sec | To Do |
| E-FOUND | F-NET-DATA | Feature | Datos/Red | Aurora + conectividad desde Lambdas + migraciones | S-SAM-01 | Alta | Alto | — | Persistencia core del dominio | — | — | DevOps/BE/Sec | To Do |
| E-FOUND | F-FE-EDGE | Feature | Frontend + Edge + Dominio | S3+CloudFront+Route53+TLS (staging) | S-SAM-01 | Alta | Alto | — | Entrega UI y acceso por dominio | — | — | DevOps/FE/Sec | To Do |
| — | E-AUTH | Epic | Auth + Tenant | Cognito + JWT + aislamiento por tenant | E-FOUND | Alta | Alto | — | — | — | — | BE/FE/DevOps/Sec | To Do |
| E-AUTH | F-AUTH-COG | Feature | Cognito + JWT | Login interno + protección de API | S-SAM-01 | Alta | Alto | — | Seguridad y base para RBAC | — | — | BE/FE/DevOps/Sec | To Do |
| E-AUTH | F-TENANT | Feature | Multi-tenant mínimo | Tenant context + enforcement por tenant_id | S-AUTH-01<br>S-DB-01 | Alta | Alto | — | Evita fuga de datos entre empresas | — | — | BE/Sec/QA | To Do |
| — | E-EMAIL | Epic | Email transaccional | SES custom para correos del producto | E-FOUND | Alta | Alto | — | — | — | — | DevOps/Sec/BE | To Do |
| E-EMAIL | F-SES | Feature | SES custom | Identidad de dominio + envío invitaciones | S-SAM-01 | Alta | Alto | — | Invitaciones reales y marca | — | — | DevOps/Sec/BE | To Do |
| — | E-ACC | Epic | US-01 Accesos | Usuarios + roles + permisos | E-AUTH | Alta | Alto | — | — | — | — | BE/FE/Sec/QA | To Do |
| E-ACC | F-ACC-USER | Feature | Usuarios y RBAC | Invitar, asignar roles, desactivar, acceso denegado | S-AUTH-01<br>S-TEN-01 | Alta | Alto | — | Seguridad y operación básica del ATS | — | — | BE/FE/Sec/QA | To Do |
| — | E-JOBS | Epic | US-02 Vacantes | Crear/publicar/pausar/cerrar + listado | E-ACC | Alta | Alto | — | — | — | — | BE/FE/QA | To Do |
| E-JOBS | F-JOBS-CORE | Feature | Vacante core | CRUD + estados + listado | S-US01-B<br>S-DB-01<br>S-TEN-01 | Alta | Medio | — | Inicia el funnel de contratación | — | — | BE/FE/QA | To Do |
| F-SAM | S-SAM-01 | Story | Repos + SAM skeleton (dev/staging) | SAM deployable por ambiente, con outputs y naming | — | Alta | Alto | 8 | Volumen inicial alto + coordinación CI/CD + seguridad. | Deploy SAM a dev y staging sin pasos manuales<br>Parámetros por ambiente definidos (nombres, tags, outputs)<br>Rollback básico posible (re-deploy versión previa) | ✅CR<br>✅Unit (≥80% módulos tocados)<br>✅Func<br>✅Doc mínima<br>✅Staging<br>✅AC verificados | DevOps/Sec | To Do |
| S-SAM-01 | T-SAM-01A | Task | samconfig + parámetros por env | Definir dev/staging (stack names, tags, outputs) | — | Alta | Medio | 2 | Trabajo base repetible; reduce fricción diaria. | — | ✅CR<br>✅Unit<br>✅Staging | DevOps | To Do |
| S-SAM-01 | T-SAM-01B | Task | CI/CD SAM | Pipeline build/package/deploy y rollback básico | T-SAM-01A | Alta | Alto | 3 | Riesgo operativo; requiere integración con repo/credenciales. | — | ✅CR<br>✅Unit<br>✅Staging | DevOps | To Do |
| S-SAM-01 | T-SAM-01C | Task | Secrets/Config | SSM/Secrets Manager + IAM least-privilege | T-SAM-01A | Alta | Medio | 3 | Config sensible transversal (DB/Cognito/SES). | — | ✅CR<br>✅Unit<br>✅Staging | DevOps/Sec | To Do |
| F-NET-DATA | S-DB-01 | Story | Aurora Postgres + migraciones base | DB operativa con schema mínimo para MVP | S-SAM-01 | Alta | Alto | 8 | Provision DB + conectividad + migraciones suele tener edge cases. | Aurora accesible desde Lambdas en dev/staging<br>Migraciones ejecutan OK desde pipeline/command<br>Tablas base creadas: Tenant, User, Job, JobStage (mínimo) | ✅CR<br>✅Unit (≥80% módulos tocados)<br>✅Func<br>✅Doc mínima<br>✅Staging<br>✅AC verificados | DevOps/BE | To Do |
| S-DB-01 | T-DB-01A | Task | Migraciones iniciales | Crear tablas/índices mínimos (Tenant/User/Job/JobStage) | — | Alta | Alto | 3 | Dominio core; requiere validación de esquema e índices. | — | ✅CR<br>✅Unit<br>✅Staging | BE | To Do |
| S-DB-01 | T-DB-01B | Task | Seed mínimo | Tenant demo + admin bootstrap (staging) | T-DB-01A | Alta | Medio | 2 | Facilita QA/demo y reduce setup manual. | — | ✅CR<br>✅Unit<br>✅Staging | BE/QA | To Do |
| S-DB-01 | T-DB-01C | Task | Conectividad Lambdas↔Aurora | Variables, timeouts, pooling, acceso seguro | S-SAM-01 | Alta | Alto | 3 | Frecuente fuente de timeouts/errores en serverless. | — | ✅CR<br>✅Unit<br>✅Staging | DevOps/BE/Sec | To Do |
| F-FE-EDGE | S-FE-DEP-01 | Story | Deploy SPA a S3+CloudFront (staging) | Hosting estático con CDN y deploy automatizado | S-SAM-01 | Media | Medio | 5 | Infra + cache invalidation y pipeline FE. | URL staging funciona (CloudFront) y sirve la SPA<br>Deploy automático desde CI/CD<br>Invalidation o versionado resuelto para cambios | ✅CR<br>✅Unit (≥80% módulos tocados)<br>✅Func<br>✅Doc mínima<br>✅Staging<br>✅AC verificados | DevOps/FE | To Do |
| S-FE-DEP-01 | T-FE-DEP-01A | Task | Bucket + CloudFront + pipeline FE | Recursos y deploy con invalidation | — | Media | Medio | 3 | Volumen moderado; integración CI/CD. | — | ✅CR<br>✅Unit<br>✅Staging | DevOps/FE | To Do |
| S-FE-DEP-01 | T-FE-DEP-01B | Task | Hardening headers/cache | Cache policies + headers seguridad básicos | T-FE-DEP-01A | Media | Medio | 2 | Reduce riesgos básicos OWASP y bugs de cache. | — | ✅CR<br>✅Unit<br>✅Staging | DevOps/Sec | To Do |
| F-FE-EDGE | S-DNS-01 | Story | Dominio + TLS (Route53 + ACM + CloudFront) | ats.tudominio.com con HTTPS válido | S-FE-DEP-01 | Alta | Alto | 5 | DNS/ACM puede demorar y tiene dependencias/regiones. | Existe hosted zone o integración con zona existente<br>ACM certificado válido y aplicado a CloudFront<br>Dominio resuelve a CloudFront con HTTPS | ✅CR<br>✅Unit (≥80% módulos tocados)<br>✅Func<br>✅Doc mínima<br>✅Staging<br>✅AC verificados | DevOps/Sec | To Do |
| S-DNS-01 | T-DNS-01A | Task | Route53 hosted zone + records | Alias A/AAAA a CloudFront | — | Alta | Medio | 2 | Setup estándar pero sensible a errores. | — | ✅CR<br>✅Unit<br>✅Staging | DevOps | To Do |
| S-DNS-01 | T-DNS-01B | Task | ACM cert + validación DNS | Emitir cert y adjuntar a CloudFront | T-DNS-01A | Alta | Alto | 3 | Validación/región y propagación DNS son riesgos. | — | ✅CR<br>✅Unit<br>✅Staging | DevOps/Sec | To Do |
| F-AUTH-COG | S-AUTH-01 | Story | Cognito + JWT authorizer (login interno) | Login de usuarios internos y API protegida por JWT | S-SAM-01 | Alta | Alto | 8 | Integración FE/BE + configuración Cognito/JWT y flujos. | Usuario interno puede iniciar sesión y obtener JWT<br>API Gateway valida JWT en endpoints privados<br>Logout/expiración manejados (al menos redirect a login) | ✅CR<br>✅Unit (≥80% módulos tocados)<br>✅Func<br>✅Doc mínima<br>✅Staging<br>✅AC verificados | BE/FE/DevOps/Sec | To Do |
| S-AUTH-01 | T-AUTH-01A | Task | Cognito UserPool + app client | Grupos/claims mínimos + config MFA opcional | — | Alta | Alto | 3 | Config sensible, impacta todo acceso. | — | ✅CR<br>✅Unit<br>✅Staging | DevOps/Sec | To Do |
| S-AUTH-01 | T-AUTH-01B | Task | API Gateway JWT authorizer | Proteger rutas privadas y manejar 401/403 | T-AUTH-01A | Alta | Alto | 3 | Bloqueante de seguridad; requiere pruebas. | — | ✅CR<br>✅Unit<br>✅Staging | DevOps/BE/Sec | To Do |
| S-AUTH-01 | T-AUTH-01C | Task | UI Login + sesión | Pantalla login + persistencia token + logout | — | Alta | Medio | 2 | Volumen moderado FE. | — | ✅CR<br>✅Unit<br>✅Staging | FE | To Do |
| F-TENANT | S-TEN-01 | Story | Aislamiento por tenant | Tenant context + enforcement tenant_id en todas las operaciones | S-AUTH-01<br>S-DB-01 | Alta | Alto | 5 | Riesgo crítico: data leaks. Debe ser deny-by-default. | Todas las consultas filtran por tenant_id<br>Si falta tenant context, se rechaza la operación<br>Tests (unit/func) demuestran que no hay acceso cross-tenant | ✅CR<br>✅Unit (≥80% módulos tocados)<br>✅Func<br>✅Doc mínima<br>✅Staging<br>✅AC verificados | BE/Sec/QA | To Do |
| S-TEN-01 | T-TEN-01A | Task | Tenant context | Extraer tenantId desde JWT/claims y propagarlo | — | Alta | Alto | 2 | Impacto transversal; define contrato de seguridad. | — | ✅CR<br>✅Unit<br>✅Staging | BE/Sec | To Do |
| S-TEN-01 | T-TEN-01B | Task | Enforcement en queries/servicios | Añadir tenant_id a repos/queries + deny | T-TEN-01A | Alta | Alto | 2 | Trabajo repetitivo pero necesario. | — | ✅CR<br>✅Unit<br>✅Staging | BE | To Do |
| S-TEN-01 | T-TEN-01C | Task | QA aislamiento tenant | Casos cross-tenant deben fallar (401/403) | T-TEN-01B | Alta | Alto | 1 | Previene regresiones críticas. | — | ✅CR<br>✅Unit<br>✅Staging | QA | To Do |
| F-SES | S-SES-01 | Story | SES custom (dominio) | Enviar emails desde dominio propio (invitaciones) | S-SAM-01 | Alta | Alto | 5 | DNS + verificación + reputación pueden bloquear envío. | Dominio verificado en SES + DKIM activo<br>SPF/DMARC configurados (mínimo) y envío permitido<br>Servicio backend puede enviar email de prueba en staging | ✅CR<br>✅Unit (≥80% módulos tocados)<br>✅Func<br>✅Doc mínima<br>✅Staging<br>✅AC verificados | DevOps/Sec/BE | To Do |
| S-SES-01 | T-SES-01A | Task | Verificación dominio + DKIM | Agregar records DNS requeridos | — | Alta | Alto | 2 | Dependiente de DNS; puede demorar. | — | ✅CR<br>✅Unit<br>✅Staging | DevOps/Sec | To Do |
| S-SES-01 | T-SES-01B | Task | SPF/DMARC + permisos envío | Config identidad + políticas | T-SES-01A | Alta | Alto | 2 | Evita spam y fallas de entrega. | — | ✅CR<br>✅Unit<br>✅Staging | DevOps/Sec | To Do |
| S-SES-01 | T-SES-01C | Task | Integración envío en backend | Plantilla invitación + retry básico | T-SES-01B | Alta | Medio | 1 | Trabajo limitado, pero clave para US01-A. | — | ✅CR<br>✅Unit<br>✅Staging | BE | To Do |
| F-ACC-USER | S-US01-A | Story | Invitar usuario | Admin invita usuario con nombre+email y rol inicial | S-AUTH-01<br>S-TEN-01<br>S-SES-01 | Alta | Alto | 5 | Integra Cognito + DB + SES; errores deben ser claros. | Admin puede invitar usuario con nombre+email<br>Al invitar puede asignar rol (Admin/Recruiter/HM) o default<br>El usuario recibe email de invitación (SES custom) o queda pendiente con estado claro | ✅CR<br>✅Unit (≥80% módulos tocados)<br>✅Func<br>✅Doc mínima<br>✅Staging<br>✅AC verificados | BE/FE/QA | To Do |
| S-US01-A | T-US01-A-BE | Task | API invite (Cognito + DB) | POST /users/invite + AdminCreateUser + persistencia | S-DB-01<br>T-SES-01C | Alta | Alto | 3 | Integración externa + manejo de errores. | — | ✅CR<br>✅Unit<br>✅Staging | BE/Sec | To Do |
| S-US01-A | T-US01-A-FE | Task | UI Usuarios (listado + invitar) | Tabla usuarios + modal invitar + validaciones | — | Alta | Medio | 2 | UI estándar con estados. | — | ✅CR<br>✅Unit<br>✅Staging | FE | To Do |
| S-US01-A | T-US01-A-QA | Task | QA invitación | Happy path + invalid/duplicate + permisos | — | Alta | Medio | 1 | Cobertura funcional mínima. | — | ✅CR<br>✅Unit<br>✅Staging | QA | To Do |
| F-ACC-USER | S-US01-B | Story | Roles + permisos (RBAC) | Asignar rol y restringir menús/acciones en UI y API | S-US01-A<br>S-AUTH-01 | Alta | Alto | 5 | Seguridad transversal; requiere matriz de permisos y pruebas. | Admin asigna rol a un usuario existente<br>UI muestra solo menús/acciones permitidas<br>API retorna 403 cuando rol no autoriza una acción | ✅CR<br>✅Unit (≥80% módulos tocados)<br>✅Func<br>✅Doc mínima<br>✅Staging<br>✅AC verificados | BE/FE/Sec/QA | To Do |
| S-US01-B | T-US01-B-PO | Task | Matriz permisos MVP | Definir acciones mínimas por rol (MVP) | — | Alta | Alto | 1 | Reduce ambigüedad y retrabajo. | — | ✅Doc<br>✅AC acordados | PO/Sec | To Do |
| S-US01-B | T-US01-B-BE | Task | Guards RBAC en API | Deny-by-default por endpoint/acción | T-US01-B-PO | Alta | Alto | 2 | Impacto transversal; clave de seguridad. | — | ✅CR<br>✅Unit<br>✅Staging | BE/Sec | To Do |
| S-US01-B | T-US01-B-FE | Task | Guards RBAC en UI | Menús/botones por rol + route guards | T-US01-B-PO | Alta | Medio | 2 | Evita confusión y acciones inválidas. | — | ✅CR<br>✅Unit<br>✅Staging | FE | To Do |
| S-US01-B | T-US01-B-QA | Task | QA RBAC | Matriz de casos por rol (leer/editar) | T-US01-B-BE | Alta | Alto | 1 | Previene regresiones críticas. | — | ✅CR<br>✅Unit<br>✅Staging | QA | To Do |
| F-ACC-USER | S-US01-C | Story | Desactivar usuario | Admin desactiva usuario para que no pueda iniciar sesión | S-US01-B | Alta | Medio | 3 | CRUD + bloqueo en proveedor y/o flag en app. | Admin puede desactivar usuario<br>Usuario desactivado no puede iniciar sesión<br>Estado de usuario se refleja en el listado | ✅CR<br>✅Unit (≥80% módulos tocados)<br>✅Func<br>✅Doc mínima<br>✅Staging<br>✅AC verificados | BE/FE/QA | To Do |
| S-US01-C | T-US01-C-BE | Task | Endpoint desactivar | PATCH /users/:id deactivate + bloqueo en Cognito/flag | S-US01-B | Alta | Medio | 1.5 | Implementación directa con edge cases (sesión activa). | — | ✅CR<br>✅Unit<br>✅Staging | BE/Sec | To Do |
| S-US01-C | T-US01-C-FE | Task | UI desactivar | Acción desactivar + confirmación + feedback | — | Alta | Bajo | 1 | UI estándar. | — | ✅CR<br>✅Unit<br>✅Staging | FE | To Do |
| S-US01-C | T-US01-C-QA | Task | QA desactivación | Verificar login bloqueado + mensajes | — | Alta | Medio | 0.5 | Validación funcional. | — | ✅CR<br>✅Unit<br>✅Staging | QA | To Do |
| F-ACC-USER | S-US01-D | Story | Acceso denegado “Usuarios” | No-admin no puede acceder a la sección Usuarios | S-US01-B | Alta | Bajo | 2 | Guard UI + API hardening + mensajes claros. | No-admin no puede ver/abrir “Usuarios”<br>Mensaje de acceso denegado claro<br>No se filtran datos (API/UI) | ✅CR<br>✅Unit (≥80% módulos tocados)<br>✅Func<br>✅Doc mínima<br>✅Staging<br>✅AC verificados | BE/FE/QA | To Do |
| S-US01-D | T-US01-D-FE | Task | Route guard + página 403 | Bloqueo de rutas + pantalla de error | — | Alta | Bajo | 1 | Implementación rápida, mejora UX. | — | ✅CR<br>✅Unit<br>✅Staging | FE | To Do |
| S-US01-D | T-US01-D-BE | Task | Hardening API 403 | Asegurar 403 consistente en endpoints de admin | T-US01-B-BE | Alta | Medio | 1 | Evita leaks por endpoints. | — | ✅CR<br>✅Unit<br>✅Staging | BE/Sec | To Do |
| S-US01-D | T-US01-D-QA | Task | QA no-admin | Verificación de bloqueo UI + API | — | Alta | Bajo | 0.5 | Validación rápida. | — | ✅CR<br>✅Unit<br>✅Staging | QA | To Do |
| F-JOBS-CORE | S-US02-A | Story | Crear vacante (draft) | Crear vacante con campos mínimos y responsables | S-US01-B<br>S-DB-01<br>S-TEN-01 | Alta | Medio | 5 | CRUD + validaciones + permisos; base del funnel. | Reclutadora crea vacante con título/área/ubicación/tipo contrato/seniority<br>Si faltan obligatorios, muestra error por campo<br>Vacante queda guardada como Draft y respeta tenant/permisos | ✅CR<br>✅Unit (≥80% módulos tocados)<br>✅Func<br>✅Doc mínima<br>✅Staging<br>✅AC verificados | BE/FE/QA | To Do |
| S-US02-A | T-US02-A-BE | Task | API POST/PUT Job | Validaciones + tenant + RBAC | S-US01-B<br>S-TEN-01 | Alta | Medio | 2 | Lógica estándar con validación. | — | ✅CR<br>✅Unit<br>✅Staging | BE | To Do |
| S-US02-A | T-US02-A-FE | Task | Formulario vacante | Campos mínimos + validación UI + estados | — | Alta | Medio | 2 | UI moderada. | — | ✅CR<br>✅Unit<br>✅Staging | FE | To Do |
| S-US02-A | T-US02-A-QA | Task | QA crear/editar | Required + permisos + tenant | — | Alta | Medio | 1 | Cobertura funcional. | — | ✅CR<br>✅Unit<br>✅Staging | QA | To Do |
| F-JOBS-CORE | S-US02-B | Story | Publicar vacante | Cambiar Draft → Abierta y hacerla visible | S-US02-A | Alta | Bajo | 3 | Cambio de estado + confirmación; bajo riesgo. | Publicar cambia estado a OPEN<br>Vacante aparece como Abierta en listados<br>Acción respeta permisos | ✅CR<br>✅Unit (≥80% módulos tocados)<br>✅Func<br>✅Doc mínima<br>✅Staging<br>✅AC verificados | BE/FE/QA | To Do |
| S-US02-B | T-US02-B-BE | Task | Estado Draft→Open | PATCH/command publicar + validación | S-US02-A | Alta | Bajo | 1 | Implementación directa. | — | ✅CR<br>✅Unit<br>✅Staging | BE | To Do |
| S-US02-B | T-US02-B-FE | Task | Acción publicar | Botón publicar + confirmación | — | Alta | Bajo | 1 | UI simple. | — | ✅CR<br>✅Unit<br>✅Staging | FE | To Do |
| S-US02-B | T-US02-B-QA | Task | QA publicar | Verificar estado + permisos | — | Alta | Bajo | 1 | Validación funcional. | — | ✅CR<br>✅Unit<br>✅Staging | QA | To Do |
| F-JOBS-CORE | S-US02-C | Story | Pausar/Cerrar vacante | Cambiar estado a PAUSED/CLOSED y reflejarlo | S-US02-B | Alta | Alto | 5 | Estados afectan proceso; riesgo por reglas/transiciones. | Pausar cambia estado a PAUSED; Cerrar a CLOSED<br>Estado se refleja en listado<br>Acción respeta permisos y valida transiciones | ✅CR<br>✅Unit (≥80% módulos tocados)<br>✅Func<br>✅Doc mínima<br>✅Staging<br>✅AC verificados | BE/FE/QA/Sec | To Do |
| S-US02-C | T-US02-C-BE | Task | Transiciones y reglas | Implementar estados + validaciones + RBAC | S-US01-B | Alta | Alto | 2 | Riesgo por reglas de negocio. | — | ✅CR<br>✅Unit<br>✅Staging | BE/Sec | To Do |
| S-US02-C | T-US02-C-FE | Task | UI pausar/cerrar | Acciones + badges/estado | — | Alta | Medio | 2 | UI moderada. | — | ✅CR<br>✅Unit<br>✅Staging | FE | To Do |
| S-US02-C | T-US02-C-QA | Task | QA transiciones | Casos por estado + permisos | — | Alta | Alto | 1 | Previene inconsistencias. | — | ✅CR<br>✅Unit<br>✅Staging | QA | To Do |
| F-JOBS-CORE | S-US02-D | Story | Listado de vacantes + filtro | Ver vacantes y filtrar por estado | S-US02-A | Alta | Bajo | 3 | Listados suelen ser rápidos, pero requieren tenant+RBAC. | Listado muestra vacantes con estado<br>Filtro OPEN/PAUSED/CLOSED funciona<br>Respeta tenant/permisos | ✅CR<br>✅Unit (≥80% módulos tocados)<br>✅Func<br>✅Doc mínima<br>✅Staging<br>✅AC verificados | BE/FE/QA | To Do |
| S-US02-D | T-US02-D-BE | Task | GET list + filtro | Endpoint listado con filtros por estado | S-TEN-01 | Alta | Bajo | 1 | Implementación directa. | — | ✅CR<br>✅Unit<br>✅Staging | BE | To Do |
| S-US02-D | T-US02-D-FE | Task | Tabla + filtro UI | Tabla vacantes + select estado | — | Alta | Bajo | 1 | UI simple. | — | ✅CR<br>✅Unit<br>✅Staging | FE | To Do |
| S-US02-D | T-US02-D-QA | Task | QA listado/filtros | Validar filtros y permisos | — | Alta | Bajo | 1 | Validación funcional. | — | ✅CR<br>✅Unit<br>✅Staging | QA | To Do |

---
## Plan de sprints sugerido (25 SP/sprint, medido en Stories)

| Sprint | SP (Stories) | Items | Riesgo |

|---:|---:|---|---|

| 1 | 24 | S-SAM-01 (8), S-DB-01 (8), S-AUTH-01 (8) | Alto |

| 2 | 25 | S-TEN-01 (5), S-SES-01 (5), S-US01-A (5), S-US01-B (5), S-US02-A (5) | Medio/Alto |

| 3 | 23 | S-US02-B (3), S-US02-D (3), S-US02-C (5), S-US01-D (2), S-FE-DEP-01 (5), S-DNS-01 (5) | Medio |

| 4 | 3–8 | S-US01-C (3) + hardening/bugs/buffer | Bajo |
