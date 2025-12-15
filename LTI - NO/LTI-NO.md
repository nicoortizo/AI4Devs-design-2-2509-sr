# LTI – Applicant Tracking System para Pymes y Startups LATAM

## 1. Descripción breve

**LTI** es un Applicant Tracking System (ATS) SaaS diseñado específicamente para **pymes y startups de 50–200 empleados** con equipos de RRHH pequeños (1–5 recruiters).

Centraliza todo el proceso de reclutamiento —desde la publicación de la vacante hasta la contratación— en una única plataforma con **pipeline visual, comunicación integrada con candidatos y métricas accionables**, para reemplazar el caos de Excel, correo y formularios dispersos por un flujo ordenado, colaborativo y medible.

---

## 2. Valor añadido

- **Pensado para equipos pequeños, no para corporaciones**  
  LTI nace para quienes no tienen tiempo ni recursos para implantar un ATS enterprise. Viene con flujos estándar, plantillas y configuración mínima para estar operativo en días, no meses.

- **Flujo opinado y listo para usar**  
  En lugar de dar infinitas opciones, LTI ofrece un pipeline estándar de selección (Aplicación → Screening → Entrevistas → Oferta → Contratado/No contratado) que cubre la mayoría de los casos y se puede ajustar gradualmente.

- **Centralización real de la información**  
  Vacantes, candidatos, entrevistas, feedback y comunicaciones viven en un mismo lugar. Se elimina la duplicación de datos y se reduce el riesgo de errores y olvidos.

- **Mejor experiencia del candidato por diseño**  
  Confirmaciones, invitaciones y rechazos salen desde plantillas claras y consistentes. El equipo no tiene que “acordarse” de escribir: el flujo de trabajo lo impulsa.

- **Métricas para decidir, no solo para mirar**  
  Tiempo de cobertura, embudo por etapa y conversiones se calculan automáticamente a partir del pipeline. Dirección y RRHH pueden detectar cuellos de botella y ajustar estrategias.

---

## 3. Ventajas competitivas

1. **Time-to-value muy corto**  
   Onboarding guiado, flujos estándar y formularios predefinidos permiten que una pyme pase de Excel/correo a LTI en menos de una semana, sin proyectos de consultoría.

2. **Experiencia pensada para hiring managers**  
   Interfaz simple para que los managers vean sus vacantes, candidatos y dejen feedback con pocos clics. Se reduce la fricción clásica de “otra herramienta más”.

3. **Enfoque en el segmento 50–200 empleados (Latam)**  
   Tanto el producto como el roadmap se diseñan con la realidad de este segmento en mente: recursos limitados, combinación de roles tech/no-tech y fuerte dependencia de canales como LinkedIn y bolsas locales.

4. **Simplicidad operativa + profundidad suficiente**  
   LTI ofrece lo esencial de un ATS moderno (pipeline, base de candidatos, entrevistas, comunicación, métricas) sin la complejidad de módulos raramente usados.

5. **Base preparada para crecer**  
   Aunque el MVP se centra en lo esencial, la arquitectura está pensada para incorporar en siguientes releases multiposting, integraciones con HRIS/nómina, portal del candidato, automatizaciones y parsing de CV.

---

## 4. Funciones principales

### 4.1 Funciones Core (MVP – indispensables)

Estas funciones son las mínimas necesarias para que LTI pueda reemplazar Excel/Correo y operar un proceso de selección de punta a punta.

1. **Gestión de vacantes**  
   Crear, editar, pausar y cerrar vacantes con campos básicos (título, área, ubicación, tipo de contrato, seniority, rango salarial opcional) y responsables asignados (recruiter, hiring manager).

2. **Pipeline visual por vacante**  
   Vista tipo kanban con las etapas estándar del proceso (Aplicación → Screening → Entrevista(s) → Oferta → Contratado/No contratado), permitiendo mover candidatos entre etapas con drag & drop y registrando fecha/hora de entrada en cada etapa.

3. **Base de datos unificada de candidatos (Ficha 360°)**  
   Ficha completa con datos de contacto, CV adjunto, otros documentos, tags y notas internas, además del historial de procesos y un timeline de eventos por candidato.

4. **Captura de candidatos vía formulario web**  
   Formularios de aplicación enlazables (por vacante o generales) que crean automáticamente candidatos en la etapa inicial con sus datos y CV.

5. **Captura de candidatos vía correo electrónico**  
   Dirección de email (general o por vacante) para transformar CVs recibidos en nuevos candidatos dentro del sistema, evitando carga manual.

6. **Alta manual de candidatos**  
   Posibilidad de crear candidatos manualmente (por ejemplo, referidos) asociándolos a una vacante o al pool general.

7. **Búsqueda y filtrado básicos**  
   Búsqueda por nombre/email/teléfono y filtros por vacante, etapa, tags, estado (activo/inactivo) y fecha de creación para localizar candidatos rápidamente.

8. **Programación y gestión de entrevistas**  
   Registro de entrevistas con fecha/hora, modalidad (online/presencial), tipo (screening, técnica, cultural) y participantes internos. Vista de entrevistas próximas y realizadas por vacante y candidato.

9. **Registro de feedback de entrevistas**  
   Formulario simple para cada entrevistador (recomendación, puntuación, comentario), con consolidación de feedback por candidato para apoyar la decisión de contratación.

10. **Gestión de ofertas y decisiones de contratación**  
    Etapa de “Oferta” donde registrar el estado de la propuesta (enviada/aceptada/rechazada) y marcar candidatos como Contratado/No contratado con motivo.

11. **Comunicación con candidatos mediante plantillas de email**  
    Envío de correos desde la ficha del candidato usando plantillas predefinidas (confirmación, invitación, recordatorio, avance, rechazo), con historial de mensajes asociado.

12. **Panel de control y reportes básicos**  
    Dashboard con indicadores clave: número de vacantes abiertas, candidatos por etapa (embudo), contrataciones por período y tiempo medio de cobertura por vacante.

13. **Gestión de usuarios y roles**  
    Creación y administración de usuarios con roles básicos (Admin, Recruiter, Hiring manager) y permisos asociados para controlar acceso a vacantes y candidatos.

14. **Colaboración interna (notas y menciones)**  
    Notas internas en candidatos/vacantes y posibilidad de mencionar a otros usuarios para coordinar acciones y solicitar feedback.

15. **Privacidad y cumplimiento básico**  
    Casilla de consentimiento de tratamiento de datos en formularios, opción de marcar candidatos como “no contactar”, y capacidad de anonimizar/eliminar datos personales bajo solicitud manteniendo solo métricas agregadas.

---

### 4.2 Funciones Nice to Have (roadmap temprano)

Estas funciones aportan valor diferencial y paridad competitiva, pero no son imprescindibles para el primer MVP en producción.

1. **Página de carreras / portal de empleo propio**  
   Página pública que lista todas las vacantes activas de la empresa y enlaza a los formularios de aplicación correspondientes.

2. **Integración con calendarios (Google/Microsoft 365)**  
   Sincronizar entrevistas con los calendarios personales de los participantes internos y enviar invitaciones automáticas.

3. **Integración con email (sync básico)**  
   Conectar cuentas de correo para que respuestas de candidatos se reflejen automáticamente en el timeline de la ficha.

4. **Multiposting a portales de empleo y redes**  
   Publicar vacantes desde LTI en múltiples job boards y redes (LinkedIn, Indeed, bolsas locales) sin repetir datos.

5. **Búsqueda avanzada y vistas guardadas**  
   Búsqueda combinada por filtros complejos y palabras clave en CV/notas, con posibilidad de guardar vistas frecuentes.

6. **Biblioteca de scorecards y plantillas de entrevista**  
   Conjunto de formularios de evaluación para roles típicos (ventas, soporte, desarrollo, etc.) reutilizables en nuevas vacantes.

7. **Portal del candidato (estado del proceso)**  
   Área donde el candidato puede consultar su estado en el proceso, actualizar algunos datos y ver la comunicación relevante.

8. **API pública e integraciones con HRIS / nómina**  
   Endpoints para sincronizar contrataciones y datos básicos hacia sistemas de RRHH/nómina y recibir eventos desde otras herramientas.

9. **Parsing de CV (básico)**  
   Detección automática de nombre, contacto y experiencia principal desde el CV para reducir la carga manual.

10. **Automatizaciones simples (workflows)**  
    Reglas configurables como “al pasar a etapa Entrevista enviar email X” o “si un candidato lleva N días sin movimiento, notificar al recruiter”.

---

## 5. Requerimientos no funcionales (visión resumida)

Aunque no son “funciones” visibles, influyen directamente en el diseño del producto y su experiencia:

- **Usabilidad / adoptabilidad**: curva de aprendizaje baja, tareas básicas en <1h de formación, interfaz responsive.  
- **Rendimiento**: vistas principales y cambios de etapa con latencias <1s en uso normal; búsquedas paginadas <3s con volúmenes moderados.  
- **Disponibilidad**: objetivo 99,5 % mensual con backups diarios de base de datos y adjuntos.  
- **Seguridad**: HTTPS en todos los entornos productivos, manejo seguro de sesiones, cifrado de datos sensibles en reposo.  
- **Privacidad (GDPR/LGPD básico)**: registro de consentimientos, export de datos a demanda y políticas de retención configurables.  
- **Escalabilidad**: arquitectura multi-tenant preparada para crecer en número de empresas y usuarios sin rediseños drásticos.  
- **Observabilidad y auditoría**: logs de eventos clave (creación/edición de vacante, cambios de etapa, accesos sensibles) y métricas técnicas básicas.  
- **Localización**: interfaz inicialmente en español Latam con soporte limpio para futuros idiomas.  
- **Mantenibilidad**: código modular por dominio (vacantes, candidatos, entrevistas, reporting) y tests automatizados para flujos críticos.  
- **Interoperabilidad**: uso de JSON/REST y CSV para import/export, versionado de API para evoluciones futuras.

---

## 6. Lean Canvas de LTI ATS (resumen)

![Lean Canvas](lean-canvas.png)

- Problema: procesos dispersos, falta de visibilidad, mala experiencia del candidato.  
- Segmentos: startups/pymes 50–200 empleados, equipos de RRHH 1–5 recruiters, hiring managers.  
- Propuesta de valor: ATS simple, opinado y listo para usar que reemplaza Excel en menos de una semana.  
- Solución: pipeline visual, base 360° de candidatos, captura por formularios/email, entrevistas + feedback, comunicación integrada, métricas.  
- Ventaja injusta: foco extremo en Latam 50–200, flujos y plantillas adaptados, onboarding muy rápido.  
- Métricas clave: time-to-fill, time-to-first-contact, % vacantes gestionadas 100 % en LTI, uso de feedback, retención.  
- Canales: product-led (free trial), LinkedIn outbound, partners de RRHH, contenido educativo.  
- Costes: producto/ingeniería, infraestructura, soporte, marketing/ventas, legal/compliance.  
- Ingresos: suscripción SaaS (planes según usuarios/vacantes), add-ons y servicios de onboarding/consultoría.

---

# LTI ATS – Descripción detallada de Casos de Uso (Opción B)

Este documento describe las **acciones** de cada caso de uso atómico definido en la **Opción B** para las tres funcionalidades principales:

1. Gestión de vacantes  
2. Captura de candidatos vía formulario web  
3. Búsqueda y filtrados básicos  

Cada caso de uso incluye: **ID, Nombre, Actores, Precondiciones, Postcondiciones, Flujo principal** y, cuando aplica, **flujos alternativos / excepciones**.

---

## 1. Gestión de vacantes – Casos de uso individuales
![Use Case 1](gestion-de-vacantes.svg)
### CU-01.1 – Crear vacante

**Actores principales**  
- Recruiter  
- HR Admin  

**Precondiciones**  
- El usuario ha iniciado sesión en LTI ATS.  
- El usuario tiene permisos para crear vacantes.

**Postcondiciones (éxito)**  
- Existe una nueva vacante en el sistema, en estado **“Abierta”**, con los datos mínimos obligatorios completos.  
- La vacante queda disponible para ser configurada (pipeline, responsables, publicación).

**Flujo principal**

1. El usuario accede al módulo **“Vacantes”** desde el menú principal.  
2. Selecciona la acción **“Crear vacante”**.  
3. El sistema muestra el formulario de alta de vacante.  
4. El usuario introduce los datos obligatorios:
   - Título de la vacante  
   - Área / Departamento  
   - Ubicación  
   - Tipo de contrato  
   - Seniority aproximado  
5. (Opcional) Introduce datos adicionales: rango salarial, descripción larga, requisitos, beneficios.  
6. El usuario confirma la creación (botón **“Guardar”** o equivalente).  
7. El sistema valida los datos (campos obligatorios, formatos básicos).  
8. Si la validación es correcta, el sistema:
   - Crea el registro de vacante en estado “Abierta”.  
   - Asigna un ID único interno a la vacante.  
9. El sistema muestra al usuario un mensaje de éxito y la vista de detalle de la nueva vacante.

**Flujos alternativos / excepciones**

- **FA-01.1-A – Datos incompletos o inválidos**  
  1. En el paso 7, la validación falla (campos vacíos o formato inválido).  
  2. El sistema marca los campos problemáticos y muestra mensajes de error.  
  3. El usuario corrige los datos y vuelve al paso 6.  

---

### CU-01.2 – Editar vacante

**Actores principales**  
- Recruiter  
- HR Admin  

**Precondiciones**  
- El usuario ha iniciado sesión en LTI ATS.  
- Existe al menos una vacante en el sistema.  
- El usuario tiene permisos para editarla (según rol).

**Postcondiciones (éxito)**  
- Los datos de la vacante seleccionada quedan actualizados según los cambios introducidos.  
- Se registra internamente la modificación (para auditoría / historial).

**Flujo principal**

1. El usuario accede al módulo **“Vacantes”**.  
2. Visualiza el listado de vacantes existentes.  
3. Selecciona la vacante que desea modificar.  
4. El sistema muestra la ficha de detalle de la vacante.  
5. El usuario hace clic en **“Editar”**.  
6. El sistema muestra el formulario de edición con los datos actuales cargados.  
7. El usuario modifica los campos deseados (ej.: descripción, rango salarial, requisitos, estado de la vacante).  
8. El usuario guarda los cambios.  
9. El sistema valida los datos (igual que en la creación).  
10. Si la validación es correcta, el sistema:
    - Actualiza los datos de la vacante.  
    - Registra la fecha y el usuario que ha hecho la modificación.  
11. El sistema muestra la ficha de vacante actualizada.

**Flujos alternativos / excepciones**

- **FA-01.2-A – Datos inválidos**  
  - Igual que FA-01.1-A: se indican errores, el usuario corrige y reintenta guardar.

- **FA-01.2-B – Vacante no encontrada / sin permisos**  
  1. Si el usuario no tiene permisos o la vacante fue eliminada, el sistema muestra un mensaje de error o acceso denegado.  
  2. No se realizan cambios.

---

### CU-01.3 – Pausar/Cerrar vacante

**Actores principales**  
- Recruiter  
- HR Admin  

**Precondiciones**  
- El usuario ha iniciado sesión.  
- La vacante existe y está en estado **“Abierta”**.  
- El usuario tiene permisos para modificar el estado.

**Postcondiciones (éxito)**  
- La vacante pasa al estado **“Pausada”** (no se aceptan nuevas postulaciones) o **“Cerrada”** (proceso finalizado).  
- El estado se refleja en los listados y métricas.

**Flujo principal**

1. El usuario accede a la ficha de la vacante que desea pausar o cerrar.  
2. Selecciona la acción **“Cambiar estado”**.  
3. El sistema presenta las opciones posibles:
   - Pausar  
   - Cerrar  
4. El usuario selecciona la nueva opción (por ejemplo, “Cerrar”).  
5. (Opcional) El sistema permite introducir un motivo (ej.: “posición cubierta”, “posición cancelada”).  
6. El usuario confirma el cambio.  
7. El sistema actualiza el estado de la vacante y registra fecha, hora y usuario que realizó el cambio.  
8. El sistema muestra la vacante con el nuevo estado.

**Flujos alternativos / excepciones**

- **FA-01.3-A – Estado ya definitivo**  
  1. Si la vacante está cerrada y no se permite volver atrás, el sistema muestra un mensaje indicando que no se puede modificar el estado.  

---

### CU-01.4 – Ver listado de vacantes

**Actores principales**  
- Recruiter  
- Hiring Manager  
- HR Admin  

**Precondiciones**  
- El usuario ha iniciado sesión.  

**Postcondiciones (éxito)**  
- El usuario visualiza el listado de vacantes según sus permisos, con información relevante (título, estado, área, responsable, etc.).

**Flujo principal**

1. El usuario accede al módulo **“Vacantes”** desde el menú.  
2. El sistema muestra un listado de vacantes:
   - Por defecto, vacantes **Abiertas**.  
3. El usuario puede:
   - Ordenar por fecha de creación, título, estado, área.  
   - Filtrar por estado (Abierta, Pausada, Cerrada), área, responsable.  
4. El usuario selecciona una vacante para ver su detalle (si tiene permisos).  

---

### CU-01.5 – Configurar pipeline de la vacante

**Actores principales**  
- Recruiter  
- Hiring Manager  
- HR Admin  

**Precondiciones**  
- El usuario ha iniciado sesión.  
- Existe una vacante creada.  
- El usuario tiene permisos para definir etapas.

**Postcondiciones (éxito)**  
- La vacante tiene un conjunto de etapas definidas en un orden concreto (pipeline) que se utilizará para todos los candidatos de esa vacante.

**Flujo principal**

1. El usuario abre la ficha de la vacante.  
2. Selecciona la opción **“Configurar pipeline”** o equivalente.  
3. El sistema muestra las etapas actuales del pipeline (por defecto o ya configuradas).  
4. El usuario puede:
   - Añadir nuevas etapas intermedias (ej. “Prueba técnica”).  
   - Renombrar etapas (ej. “Entrevista técnica” → “Entrevista técnica 1”).  
   - Cambiar el orden de las etapas (drag & drop).  
   - Eliminar etapas que no se usan (respetando restricciones de datos).  
5. El usuario guarda la configuración.  
6. El sistema valida que:
   - Existe al menos una etapa inicial y una final.  
   - No se rompen reglas de integridad (ej.: no eliminar etapa usada sin confirmación).  
7. El sistema persiste el pipeline actualizado y lo aplicará a los candidatos de esa vacante.

---

### CU-01.6 – Asignar responsables de la vacante

**Actores principales**  
- Recruiter  
- HR Admin  

**Precondiciones**  
- El usuario ha iniciado sesión.  
- La vacante existe.  
- Hay usuarios (recruiters, hiring managers) registrados en el sistema.

**Postcondiciones (éxito)**  
- La vacante tiene uno o más responsables asignados (recruiter principal y hiring manager principal, eventualmente secundarios).  
- Esta asignación se refleja en el listado de vacantes y se utiliza para notificaciones.

**Flujo principal**

1. El usuario accede a la ficha de la vacante.  
2. Selecciona la opción **“Asignar responsables”**.  
3. El sistema muestra:
   - Recruiter principal actual (si existe).  
   - Hiring manager asignado (si existe).  
4. El usuario selecciona desde listas de usuarios:
   - Recruiter principal / secundarios.  
   - Hiring manager principal / secundarios.  
5. El usuario guarda los cambios.  
6. El sistema registra las nuevas asignaciones y actualiza la información visible (vacante, listados, filtros).

---

## 2. Captura de candidatos vía formulario web – Casos de uso individuales
![Use Case 2](captura-de-candidatos.svg)
### CU-02.1 – Completar formulario de postulación

**Actor principal**  
- Candidato  

**Precondiciones**  
- Existe una vacante publicada con un formulario web activo.  

**Postcondiciones (éxito)**  
- El formulario está rellenado con todos los datos requeridos y listo para ser enviado.

**Flujo principal**

1. El candidato abre el enlace del formulario (desde la página de carreras, portal de empleo, etc.).  
2. El sistema muestra el formulario con la información de la vacante y los campos requeridos.  
3. El candidato introduce sus datos personales (nombre, email, teléfono, etc.).  
4. El candidato responde a las preguntas adicionales requeridas (p.ej. “¿Experiencia en X años?”).  
5. No se envía aún la información (eso sucede en CU-02.3).

---

### CU-02.2 – Adjuntar CV

**Actor principal**  
- Candidato  

**Precondiciones**  
- El candidato está en el formulario de postulación (CU-02.1).  

**Postcondiciones (éxito)**  
- El CV queda asociado al formulario de postulación y listo para ser enviado junto con el resto de datos.

**Flujo principal**

1. El candidato hace clic en el campo **“Adjuntar CV”**.  
2. Selecciona un archivo (PDF, DOCX, etc.) desde su dispositivo.  
3. El sistema sube el archivo y verifica:
   - Tamaño máximo permitido.  
   - Tipo de archivo permitido.  
4. Si la validación es correcta, el sistema indica que el archivo ha sido adjuntado con éxito.

**Flujos alternativos / excepciones**

- **FA-02.2-A – Archivo no válido**  
  - Si el tipo o tamaño es incorrecto, el sistema muestra un mensaje de error y no adjunta el archivo.

---

### CU-02.3 – Enviar postulación

**Actor principal**  
- Candidato  

**Precondiciones**  
- El candidato completó el formulario (CU-02.1) y adjuntó el CV (opcional, según requerimientos).  

**Postcondiciones (éxito)**  
- Los datos se envían al servidor y quedan listos para ser validados y procesados para crear un candidato.

**Flujo principal**

1. El candidato revisa los datos introducidos.  
2. Acepta el consentimiento de tratamiento de datos (checkbox).  
3. Hace clic en **“Enviar”**.  
4. El sistema empaqueta la información (datos + CV) y la envía al servidor.  

---

### CU-02.4 – Validar datos del formulario

**Actor principal**  
- Candidato (indirecto, recibe feedback de errores)  

**Precondiciones**  
- Se ha solicitado el envío de la postulación (CU-02.3).  

**Postcondiciones (éxito)**  
- Los datos son considerados válidos y se puede proceder a crear el registro del candidato.

**Flujo principal**

1. El servidor recibe la solicitud de postulación.  
2. El sistema valida:
   - Campos obligatorios completados.  
   - Formato de email correcto.  
   - CV presente si es obligatorio.  
   - Consentimiento marcado.  
3. Si todo es correcto, notifica que la validación fue exitosa y continúa al siguiente proceso (CU-02.5).

**Flujos alternativos / excepciones**

- **FA-02.4-A – Datos inválidos o incompletos**  
  - El sistema devuelve mensajes de error al formulario (p.ej. “Email inválido”, “Campo obligatorio vacío”).  
  - El candidato ve los errores, corrige y vuelve a CU-02.3.

---

### CU-02.5 – Crear registro de candidato

**Actor principal**  
- Recruiter (beneficiario)  

**Precondiciones**  
- La validación de datos fue exitosa (CU-02.4).  

**Postcondiciones (éxito)**  
- Se crea un nuevo registro de candidato en la base de LTI.  
- El candidato queda en etapa inicial (p.ej. “Aplicación recibida”) de la vacante correspondiente.

**Flujo principal**

1. El sistema crea el registro del candidato con:
   - Datos personales.  
   - Respuestas del formulario.  
   - CV y adjuntos.  
2. Asigna un identificador único al candidato.  
3. Registra la fecha/hora de creación y la vacante asociada.  

---

### CU-02.6 – Asociar candidato a vacante

**Actor principal**  
- Recruiter  

**Precondiciones**  
- Existe un registro de candidato recién creado (CU-02.5).  
- Existe la vacante a la que postuló.

**Postcondiciones (éxito)**  
- El candidato queda asociado a la vacante y aparece en su pipeline.

**Flujo principal**

1. El sistema vincula el nuevo candidato a la vacante indicada en el formulario.  
2. Lo coloca en la etapa inicial del pipeline (por defecto “Aplicación recibida”).  
3. El recruiter, al abrir el pipeline de la vacante, ve al candidato en la primera etapa.

---

### CU-02.7 – Notificar recepción de postulación

**Actor principal**  
- Candidato  

**Precondiciones**  
- El registro de candidato se ha creado correctamente y está asociado a la vacante.  

**Postcondiciones (éxito)**  
- El candidato recibe un mensaje de confirmación.

**Flujo principal**

1. Tras crear el candidato (CU-02.5), el sistema prepara un email de confirmación basado en una plantilla.  
2. Envía el email al correo proporcionado por el candidato.  
3. (Opcional) Muestra una página de “Gracias, hemos recibido tu postulación”.

---

### CU-02.8 – Mostrar candidato en pipeline

**Actor principal**  
- Recruiter  

**Precondiciones**  
- El candidato fue creado y asociado a una vacante.  

**Postcondiciones (éxito)**  
- El candidato es visible en el pipeline de la vacante y el recruiter puede gestionarlo (mover de etapa, ver ficha, etc.).

**Flujo principal**

1. El recruiter accede al pipeline de la vacante.  
2. El sistema muestra las etapas con sus candidatos.  
3. El nuevo candidato aparece en la etapa inicial.  

---

## 3. Búsqueda y filtrados básicos – Casos de uso individuales
![Use Case 3](busqueda-y-filtrado.svg)
### CU-03.1 – Abrir vista de candidatos

**Actores principales**  
- Recruiter  
- Hiring Manager  

**Precondiciones**  
- El usuario ha iniciado sesión.

**Postcondiciones (éxito)**  
- El usuario ve una vista inicial de candidatos (p.ej. último filtro usado o una vista por defecto).

**Flujo principal**

1. El usuario selecciona la opción **“Candidatos”** en el menú.  
2. El sistema carga la vista de candidatos con una lista inicial (ej.: todos los activos o última vista usada).  

---

### CU-03.2 – Buscar candidatos por texto

**Actores principales**  
- Recruiter  
- Hiring Manager  

**Precondiciones**  
- El usuario se encuentra en la vista de candidatos (CU-03.1).

**Postcondiciones (éxito)**  
- Se ejecuta una búsqueda por texto y se muestra una lista filtrada de candidatos que coinciden con la cadena introducida.

**Flujo principal**

1. El usuario ubica el cuadro de **búsqueda por texto**.  
2. Introduce uno o más términos (nombre, email, teléfono, etc.).  
3. Presiona Enter o el botón de buscar.  
4. El sistema ejecuta la búsqueda en la base de candidatos.  

---

### CU-03.3 – Aplicar filtros básicos

**Actores principales**  
- Recruiter  
- Hiring Manager  

**Precondiciones**  
- El usuario está en la vista de candidatos.  

**Postcondiciones (éxito)**  
- Se aplica un conjunto de filtros (vacante, etapa, estado, tags, etc.) sobre la lista de candidatos.

**Flujo principal**

1. El usuario abre el panel de filtros.  
2. Selecciona criterios como:
   - Vacante asociada  
   - Etapa del pipeline  
   - Estado (activo/inactivo)  
   - Tags (ej.: “Senior”, “Inglés C1”)  
   - Rango de fechas de creación  
3. Confirma la aplicación de filtros.  

---

### CU-03.4 – Ejecutar búsqueda/filtrado

**Actores principales**  
- Recruiter  
- Hiring Manager  

**Precondiciones**  
- El usuario ha introducido texto (CU-03.2) y/o seleccionado filtros (CU-03.3).

**Postcondiciones (éxito)**  
- El sistema devuelve una lista de candidatos que cumplen los criterios combinados de texto + filtros.

**Flujo principal**

1. El sistema construye una consulta a partir del texto y filtros seleccionados.  
2. Ejecuta la búsqueda en la base de datos.  
3. Obtiene el conjunto de candidatos que cumplen los criterios.  

---

### CU-03.5 – Mostrar lista de candidatos resultantes

**Actores principales**  
- Recruiter  
- Hiring Manager  

**Precondiciones**  
- Se ha ejecutado una búsqueda o filtrado (CU-03.4).

**Postcondiciones (éxito)**  
- El usuario ve una lista actualizada de candidatos con columnas relevantes y puede paginarla si hay muchos resultados.

**Flujo principal**

1. El sistema presenta la lista de candidatos resultante, mostrando:
   - Nombre y apellido  
   - Vacante(s) asociada(s)  
   - Etapa actual  
   - Última actualización  
2. Si el número de resultados supera el tamaño de página, el sistema muestra controles de paginación.  

---

### CU-03.6 – Ver ficha 360° del candidato

**Actores principales**  
- Recruiter  
- Hiring Manager  

**Precondiciones**  
- El usuario ve un listado de candidatos (CU-03.5).  

**Postcondiciones (éxito)**  
- El usuario visualiza la ficha completa (360°) de un candidato, con posibilidad de tomar acciones adicionales (mover de etapa, añadir notas, etc.).

**Flujo principal**

1. El usuario selecciona un candidato de la lista (clic en su nombre o acción “Ver detalle”).  
2. El sistema carga la ficha de candidato:  
   - Datos personales  
   - CV y adjuntos  
   - Procesos y vacantes en los que participó  
   - Notas internas  
   - Historial de etapas, entrevistas y comunicaciones  
3. Desde esta vista, el usuario puede navegar a otras acciones (no cubiertas en este documento, p.ej. mover de etapa, añadir nota, enviar email).

---
```mermaid
erDiagram

  TENANT {
    int id PK
    string name
    string slug
    string country
    string timezone
    datetime created_at
    datetime updated_at
  }

  USER {
    int id PK
    int tenant_id FK
    string name
    string email
    string role
    bool is_active
    datetime created_at
    datetime updated_at
  }

  JOB {
    int id PK
    int tenant_id FK
    string title
    string department
    string location
    string employment_type
    string seniority
    string status
    string description
    float salary_range_min
    float salary_range_max
    int created_by_user_id FK
    int hiring_manager_id FK
    datetime opened_at
    datetime closed_at
    datetime created_at
    datetime updated_at
  }

  JOB_STAGE {
    int id PK
    int job_id FK
    string name
    int position
    bool is_terminal
    datetime created_at
    datetime updated_at
  }

  CANDIDATE {
    int id PK
    int tenant_id FK
    string first_name
    string last_name
    string email
    string phone
    string location
    string linkedin_url
    string current_position
    string source
    bool is_active
    bool do_not_contact
    datetime created_at
    datetime updated_at
    datetime deleted_at
  }

  JOB_APPLICATION {
    int id PK
    int tenant_id FK
    int candidate_id FK
    int job_id FK
    int current_stage_id FK
    string status
    string source
    string rejection_reason
    string offer_status
    string offer_notes
    datetime applied_at
    datetime created_at
    datetime updated_at
  }

  APPLICATION_STAGE_HISTORY {
    int id PK
    int job_application_id FK
    int job_stage_id FK
    int changed_by_user_id FK
    datetime entered_at
    datetime left_at
    string comment
  }

  INTERVIEW {
    int id PK
    int job_application_id FK
    datetime scheduled_start_at
    datetime scheduled_end_at
    string type
    string mode
    string location
    string status
    int created_by_user_id FK
    datetime created_at
    datetime updated_at
  }

  INTERVIEW_FEEDBACK {
    int id PK
    int interview_id FK
    int user_id FK
    int rating
    string recommendation
    string comments
    datetime submitted_at
  }

  EMAIL_TEMPLATE {
    int id PK
    int tenant_id FK
    string code
    string name
    string subject
    string body
    string locale
    datetime created_at
    datetime updated_at
  }

  EMAIL_MESSAGE {
    int id PK
    int tenant_id FK
    int candidate_id FK
    int job_application_id FK
    int template_id FK
    string from_address
    string to_address
    string subject
    string body
    string status
    datetime sent_at
    datetime created_at
  }

  NOTE {
    int id PK
    int tenant_id FK
    int candidate_id FK
    int job_application_id FK
    int job_id FK
    int author_user_id FK
    string content
    datetime created_at
  }

  TAG {
    int id PK
    int tenant_id FK
    string name
    string type
    datetime created_at
  }

  CANDIDATE_TAG {
    int candidate_id PK, FK
    int tag_id PK, FK
    datetime created_at
  }

  ATTACHMENT {
    int id PK
    int tenant_id FK
    int candidate_id FK
    int job_application_id FK
    string file_name
    string file_type
    int file_size
    string storage_url
    bool is_cv
    datetime uploaded_at
  }

  CONSENT_LOG {
    int id PK
    int candidate_id FK
    string version
    string consent_text
    string ip_address
    string user_agent
    datetime consented_at
  }

  %% Relaciones principales

  TENANT ||--o{ USER : has
  TENANT ||--o{ JOB : has
  TENANT ||--o{ CANDIDATE : has
  TENANT ||--o{ TAG : has
  TENANT ||--o{ EMAIL_TEMPLATE : has

  JOB ||--o{ JOB_STAGE : defines
  JOB ||--o{ JOB_APPLICATION : receives

  CANDIDATE ||--o{ JOB_APPLICATION : applies_for
  CANDIDATE ||--o{ ATTACHMENT : has
  CANDIDATE ||--o{ CONSENT_LOG : has
  CANDIDATE ||--o{ EMAIL_MESSAGE : receives
  CANDIDATE ||--o{ NOTE : has
  CANDIDATE ||--o{ CANDIDATE_TAG : labeled_with

  JOB_STAGE ||--o{ APPLICATION_STAGE_HISTORY : used_in
  JOB_APPLICATION ||--o{ APPLICATION_STAGE_HISTORY : has
  JOB_APPLICATION ||--o{ INTERVIEW : has
  JOB_APPLICATION ||--o{ EMAIL_MESSAGE : related_email
  JOB_APPLICATION ||--o{ NOTE : has
  JOB_APPLICATION ||--o{ ATTACHMENT : has

  INTERVIEW ||--o{ INTERVIEW_FEEDBACK : gets

  TAG ||--o{ CANDIDATE_TAG : assigned_to

  USER ||--o{ INTERVIEW_FEEDBACK : authored
  USER ||--o{ NOTE : writes

  EMAIL_TEMPLATE ||--o{ EMAIL_MESSAGE : generates
erDiagram

  TENANT {
    int id PK
    string name
    string slug
    string country
    string timezone
    datetime created_at
    datetime updated_at
  }

  USER {
    int id PK
    int tenant_id FK
    string name
    string email
    string role
    bool is_active
    datetime created_at
    datetime updated_at
  }

  JOB {
    int id PK
    int tenant_id FK
    string title
    string department
    string location
    string employment_type
    string seniority
    string status
    string description
    float salary_range_min
    float salary_range_max
    int created_by_user_id FK
    int hiring_manager_id FK
    datetime opened_at
    datetime closed_at
    datetime created_at
    datetime updated_at
  }

  JOB_STAGE {
    int id PK
    int job_id FK
    string name
    int position
    bool is_terminal
    datetime created_at
    datetime updated_at
  }

  CANDIDATE {
    int id PK
    int tenant_id FK
    string first_name
    string last_name
    string email
    string phone
    string location
    string linkedin_url
    string current_position
    string source
    bool is_active
    bool do_not_contact
    datetime created_at
    datetime updated_at
    datetime deleted_at
  }

  JOB_APPLICATION {
    int id PK
    int tenant_id FK
    int candidate_id FK
    int job_id FK
    int current_stage_id FK
    string status
    string source
    string rejection_reason
    string offer_status
    string offer_notes
    datetime applied_at
    datetime created_at
    datetime updated_at
  }

  APPLICATION_STAGE_HISTORY {
    int id PK
    int job_application_id FK
    int job_stage_id FK
    int changed_by_user_id FK
    datetime entered_at
    datetime left_at
    string comment
  }

  INTERVIEW {
    int id PK
    int job_application_id FK
    datetime scheduled_start_at
    datetime scheduled_end_at
    string type
    string mode
    string location
    string status
    int created_by_user_id FK
    datetime created_at
    datetime updated_at
  }

  INTERVIEW_FEEDBACK {
    int id PK
    int interview_id FK
    int user_id FK
    int rating
    string recommendation
    string comments
    datetime submitted_at
  }

  EMAIL_TEMPLATE {
    int id PK
    int tenant_id FK
    string code
    string name
    string subject
    string body
    string locale
    datetime created_at
    datetime updated_at
  }

  EMAIL_MESSAGE {
    int id PK
    int tenant_id FK
    int candidate_id FK
    int job_application_id FK
    int template_id FK
    string from_address
    string to_address
    string subject
    string body
    string status
    datetime sent_at
    datetime created_at
  }

  NOTE {
    int id PK
    int tenant_id FK
    int candidate_id FK
    int job_application_id FK
    int job_id FK
    int author_user_id FK
    string content
    datetime created_at
  }

  TAG {
    int id PK
    int tenant_id FK
    string name
    string type
    datetime created_at
  }

  CANDIDATE_TAG {
    int candidate_id PK, FK
    int tag_id PK, FK
    datetime created_at
  }

  ATTACHMENT {
    int id PK
    int tenant_id FK
    int candidate_id FK
    int job_application_id FK
    string file_name
    string file_type
    int file_size
    string storage_url
    bool is_cv
    datetime uploaded_at
  }

  CONSENT_LOG {
    int id PK
    int candidate_id FK
    string version
    string consent_text
    string ip_address
    string user_agent
    datetime consented_at
  }

  %% Relaciones principales

  TENANT ||--o{ USER : has
  TENANT ||--o{ JOB : has
  TENANT ||--o{ CANDIDATE : has
  TENANT ||--o{ TAG : has
  TENANT ||--o{ EMAIL_TEMPLATE : has

  JOB ||--o{ JOB_STAGE : defines
  JOB ||--o{ JOB_APPLICATION : receives

  CANDIDATE ||--o{ JOB_APPLICATION : applies_for
  CANDIDATE ||--o{ ATTACHMENT : has
  CANDIDATE ||--o{ CONSENT_LOG : has
  CANDIDATE ||--o{ EMAIL_MESSAGE : receives
  CANDIDATE ||--o{ NOTE : has
  CANDIDATE ||--o{ CANDIDATE_TAG : labeled_with

  JOB_STAGE ||--o{ APPLICATION_STAGE_HISTORY : used_in
  JOB_APPLICATION ||--o{ APPLICATION_STAGE_HISTORY : has
  JOB_APPLICATION ||--o{ INTERVIEW : has
  JOB_APPLICATION ||--o{ EMAIL_MESSAGE : related_email
  JOB_APPLICATION ||--o{ NOTE : has
  JOB_APPLICATION ||--o{ ATTACHMENT : has

  INTERVIEW ||--o{ INTERVIEW_FEEDBACK : gets

  TAG ||--o{ CANDIDATE_TAG : assigned_to

  USER ||--o{ INTERVIEW_FEEDBACK : authored
  USER ||--o{ NOTE : writes

  EMAIL_TEMPLATE ||--o{ EMAIL_MESSAGE : generates
```
# LTI ATS – Diseño de Entidades (MVP)

Este documento define el **modelo de datos lógico** para el MVP de LTI ATS.  
Incluye las entidades, sus atributos principales y las relaciones a alto nivel.

> Nota: Los tipos de datos son orientativos (`int`, `string`, `datetime`, `bool`, `decimal`) y se pueden ajustar a la base de datos concreta (PostgreSQL, MySQL, etc.).

---

## 1. Entidades de organización y usuarios

### 1.1 Tenant

**Descripción:**  
Representa a la empresa cliente (organización) que usa LTI.

**Campos:**

- `id` (PK, int) – Identificador único del tenant.
- `name` (string) – Nombre de la empresa.
- `slug` (string) – Identificador corto para URLs / subdominio (opcional).
- `country` (string) – País principal de operación.
- `timezone` (string) – Zona horaria por defecto (ej. `America/Argentina/Cordoba`).
- `created_at` (datetime) – Fecha de creación del registro.
- `updated_at` (datetime) – Fecha de última actualización.

---

### 1.2 User

**Descripción:**  
Usuario interno del ATS: recruiters, hiring managers, admins.

**Campos:**

- `id` (PK, int) – Identificador único del usuario.
- `tenant_id` (FK → Tenant.id, int) – Tenant al que pertenece.
- `name` (string) – Nombre completo.
- `email` (string) – Email único dentro del tenant.
- `role` (string/enum) – Rol del usuario: `ADMIN`, `RECRUITER`, `HIRING_MANAGER`.
- `is_active` (bool) – Indica si puede iniciar sesión.
- `created_at` (datetime) – Fecha de creación.
- `updated_at` (datetime) – Fecha de última actualización.
- `locale` (string, opcional) – Idioma preferido (ej. `es-AR`).

**Relaciones clave:**

- `tenant_id` → **Tenant** (N usuarios por tenant).
- Puede ser creador/propietario de `Job`.
- Puede escribir `Note`, `InterviewFeedback`, etc.

---

## 2. Entidades de vacantes y pipeline

### 2.1 Job (Vacante)

**Descripción:**  
Vacante que se quiere cubrir.

**Campos:**

- `id` (PK, int) – Identificador de la vacante.
- `tenant_id` (FK → Tenant.id, int) – Tenant dueño de la vacante.
- `title` (string) – Título del puesto.
- `department` (string) – Área o departamento.
- `location` (string) – Ubicación (ciudad/país o remoto).
- `employment_type` (string/enum) – Tipo de contrato (FULL_TIME, PART_TIME, etc.).
- `seniority` (string/enum) – Nivel aproximado (JUNIOR, MID, SENIOR, etc.).
- `status` (string/enum) – Estado: `OPEN`, `PAUSED`, `CLOSED`.
- `description` (text) – Descripción larga del puesto.
- `salary_range_min` (decimal, opcional) – Rango salarial mínimo.
- `salary_range_max` (decimal, opcional) – Rango salarial máximo.
- `created_by_user_id` (FK → User.id, int) – Usuario que creó la vacante.
- `hiring_manager_id` (FK → User.id, int, opcional) – Hiring manager principal.
- `opened_at` (datetime) – Fecha en que se abrió.
- `closed_at` (datetime, opcional) – Fecha de cierre.
- `created_at` (datetime) – Fecha de creación.
- `updated_at` (datetime) – Fecha de última actualización.

**Relaciones clave:**

- `tenant_id` → **Tenant**.
- 1 **Job** → N **JobStage**.
- 1 **Job** → N **JobApplication**.

---

### 2.2 JobStage (Etapa del pipeline)

**Descripción:**  
Etapas del pipeline para una vacante concreta.

**Campos:**

- `id` (PK, int) – Identificador de la etapa.
- `job_id` (FK → Job.id, int) – Vacante a la que pertenece la etapa.
- `name` (string) – Nombre de la etapa (ej. “Aplicación”, “Screening”).
- `position` (int) – Orden de la etapa dentro del pipeline.
- `is_terminal` (bool) – Si es etapa final (Contratado/No contratado).
- `created_at` (datetime) – Fecha de creación.
- `updated_at` (datetime) – Fecha de última actualización.

**Relaciones clave:**

- `job_id` → **Job**.
- 1 **JobStage** → N **ApplicationStageHistory**.

---

## 3. Entidades de candidatos y aplicaciones

### 3.1 Candidate

**Descripción:**  
Persona candidata, independiente de una vacante concreta (base de talento).

**Campos:**

- `id` (PK, int) – Identificador del candidato.
- `tenant_id` (FK → Tenant.id, int) – Tenant dueño del candidato.
- `first_name` (string) – Nombre.
- `last_name` (string) – Apellido.
- `email` (string) – Email.
- `phone` (string) – Teléfono.
- `location` (string, opcional) – Ubicación.
- `linkedin_url` (string, opcional) – URL de LinkedIn.
- `current_position` (string, opcional) – Puesto actual.
- `source` (string/enum) – Origen (LINKEDIN, REFERRAL, JOB_BOARD, DIRECT, etc.).
- `is_active` (bool) – Si está activo en la base.
- `do_not_contact` (bool) – Si no debe ser contactado de nuevo.
- `created_at` (datetime) – Fecha de creación.
- `updated_at` (datetime) – Fecha de última actualización.
- `deleted_at` (datetime, opcional) – Para soft-delete / anonimización.

**Relaciones clave:**

- `tenant_id` → **Tenant**.
- 1 **Candidate** → N **JobApplication**.
- 1 **Candidate** → N **Attachment**.
- 1 **Candidate** → N **Note**.
- 1 **Candidate** → N **EmailMessage**.
- 1 **Candidate** → N **ConsentLog**.
- N–N con **Tag** vía **CandidateTag**.

---

### 3.2 JobApplication (Aplicación a una vacante)

**Descripción:**  
Representa a un candidato aplicado a una vacante concreta.

**Campos:**

- `id` (PK, int) – Identificador de la aplicación.
- `tenant_id` (FK → Tenant.id, int) – Tenant dueño.
- `candidate_id` (FK → Candidate.id, int) – Candidato asociado.
- `job_id` (FK → Job.id, int) – Vacante asociada.
- `current_stage_id` (FK → JobStage.id, int) – Etapa actual en el pipeline.
- `status` (string/enum) – `IN_PROCESS`, `HIRED`, `REJECTED`, `WITHDRAWN`.
- `source` (string) – Origen específico (formulario, email, import, etc.).
- `rejection_reason` (string, opcional) – Motivo de rechazo.
- `offer_status` (string/enum) – `NONE`, `SENT`, `ACCEPTED`, `DECLINED`.
- `offer_notes` (text, opcional) – Notas sobre la oferta.
- `applied_at` (datetime) – Fecha de postulación.
- `created_at` (datetime) – Fecha de creación.
- `updated_at` (datetime) – Fecha de última actualización.

**Relaciones clave:**

- `tenant_id` → **Tenant**.
- `candidate_id` → **Candidate**.
- `job_id` → **Job**.
- `current_stage_id` → **JobStage**.
- 1 **JobApplication** → N **ApplicationStageHistory**.
- 1 **JobApplication** → N **Interview**.
- 1 **JobApplication** → N **EmailMessage**.
- 1 **JobApplication** → N **Note**.
- 1 **JobApplication** → N **Attachment**.

---

### 3.3 ApplicationStageHistory

**Descripción:**  
Historial de pasos de una aplicación por el pipeline.

**Campos:**

- `id` (PK, int) – Identificador del registro.
- `job_application_id` (FK → JobApplication.id, int) – Aplicación asociada.
- `job_stage_id` (FK → JobStage.id, int) – Etapa del pipeline.
- `changed_by_user_id` (FK → User.id, int, opcional) – Usuario que realizó el cambio.
- `entered_at` (datetime) – Fecha/hora de entrada a la etapa.
- `left_at` (datetime, opcional) – Fecha/hora de salida de la etapa.
- `comment` (string/text, opcional) – Comentario asociado al cambio.

**Relaciones clave:**

- `job_application_id` → **JobApplication**.
- `job_stage_id` → **JobStage**.
- `changed_by_user_id` → **User** (opcional).

---

## 4. Entidades de entrevistas y feedback

### 4.1 Interview

**Descripción:**  
Instancia de entrevista dentro de un proceso de selección (aplicación).

**Campos:**

- `id` (PK, int) – Identificador de la entrevista.
- `job_application_id` (FK → JobApplication.id, int) – Aplicación asociada.
- `scheduled_start_at` (datetime) – Fecha/hora de inicio planificada.
- `scheduled_end_at` (datetime) – Fecha/hora de fin planificada.
- `type` (string/enum) – Tipo: PHONE, VIDEO, ONSITE, etc.
- `mode` (string, opcional) – “Remoto” / “Presencial”.
- `location` (string, opcional) – Link de videollamada o dirección física.
- `status` (string/enum) – `SCHEDULED`, `COMPLETED`, `CANCELLED`, `NO_SHOW`.
- `created_by_user_id` (FK → User.id, int) – Usuario que creó la entrevista.
- `created_at` (datetime) – Fecha de creación.
- `updated_at` (datetime) – Fecha de última actualización.

**Relaciones clave:**

- `job_application_id` → **JobApplication**.
- 1 **Interview** → N **InterviewParticipant**.
- 1 **Interview** → N **InterviewFeedback**.

---

### 4.2 InterviewParticipant

**Descripción:**  
Participantes internos en una entrevista (entrevistadores, observadores).

**Campos:**

- `id` (PK, int) – Identificador.
- `interview_id` (FK → Interview.id, int) – Entrevista asociada.
- `user_id` (FK → User.id, int) – Usuario que participa.
- `role` (string/enum) – Rol en la entrevista: `INTERVIEWER`, `OBSERVER`.
- `created_at` (datetime) – Fecha de creación.

**Relaciones clave:**

- `interview_id` → **Interview**.
- `user_id` → **User**.

---

### 4.3 InterviewFeedback

**Descripción:**  
Feedback de un entrevistador sobre una entrevista.

**Campos:**

- `id` (PK, int) – Identificador.
- `interview_id` (FK → Interview.id, int) – Entrevista evaluada.
- `user_id` (FK → User.id, int) – Entrevistador que emite el feedback.
- `rating` (int) – Puntuación numérica (ej. 1–5).
- `recommendation` (string/enum) – `STRONG_YES`, `YES`, `NEUTRAL`, `NO`, `STRONG_NO`.
- `comments` (text) – Comentarios cualitativos.
- `submitted_at` (datetime) – Fecha/hora de envío.

**Relaciones clave:**

- `interview_id` → **Interview**.
- `user_id` → **User**.

---

## 5. Entidades de comunicación y colaboración

### 5.1 EmailTemplate

**Descripción:**  
Plantillas de email configurables por tenant (confirmación, invitación, rechazo, etc.).

**Campos:**

- `id` (PK, int) – Identificador.
- `tenant_id` (FK → Tenant.id, int) – Tenant dueño.
- `code` (string) – Código funcional (APPLICATION_RECEIVED, INTERVIEW_INVITE…).
- `name` (string) – Nombre legible.
- `subject` (string) – Asunto base.
- `body` (text) – Cuerpo con placeholders (ej. `{{candidate.first_name}}`).
- `locale` (string) – Idioma (ej. `es-AR`).
- `created_at` (datetime) – Fecha de creación.
- `updated_at` (datetime) – Fecha de última actualización.

**Relaciones clave:**

- `tenant_id` → **Tenant**.
- 1 **EmailTemplate** → N **EmailMessage**.

---

### 5.2 EmailMessage

**Descripción:**  
Email concreto enviado a un candidato desde el ATS.

**Campos:**

- `id` (PK, int) – Identificador.
- `tenant_id` (FK → Tenant.id, int) – Tenant dueño.
- `candidate_id` (FK → Candidate.id, int) – Destinatario candidato.
- `job_application_id` (FK → JobApplication.id, int, opcional) – Aplicación relacionada.
- `template_id` (FK → EmailTemplate.id, int, opcional) – Plantilla usada.
- `from_address` (string) – Dirección remitente.
- `to_address` (string) – Dirección destinataria.
- `subject` (string) – Asunto final enviado.
- `body` (text) – Cuerpo final enviado.
- `status` (string/enum) – `PENDING`, `SENT`, `FAILED`.
- `sent_at` (datetime, opcional) – Fecha de envío.
- `created_at` (datetime) – Fecha de creación.

**Relaciones clave:**

- `tenant_id` → **Tenant**.
- `candidate_id` → **Candidate**.
- `job_application_id` → **JobApplication**.
- `template_id` → **EmailTemplate**.

---

### 5.3 Note

**Descripción:**  
Notas internas asociadas a candidatos, aplicaciones o vacantes.

**Campos:**

- `id` (PK, int) – Identificador.
- `tenant_id` (FK → Tenant.id, int) – Tenant dueño.
- `candidate_id` (FK → Candidate.id, int, opcional) – Candidato asociado.
- `job_application_id` (FK → JobApplication.id, int, opcional) – Aplicación asociada.
- `job_id` (FK → Job.id, int, opcional) – Vacante asociada.
- `author_user_id` (FK → User.id, int) – Autor de la nota.
- `content` (text) – Contenido de la nota.
- `created_at` (datetime) – Fecha de creación.

**Relaciones clave:**

- `tenant_id` → **Tenant**.
- `author_user_id` → **User**.
- Contexto opcional vía `candidate_id`, `job_application_id`, `job_id`.

---

### 5.4 Tag

**Descripción:**  
Etiquetas aplicables a candidatos (y potencialmente a otras entidades).

**Campos:**

- `id` (PK, int) – Identificador.
- `tenant_id` (FK → Tenant.id, int) – Tenant dueño.
- `name` (string) – Nombre de la etiqueta (ej. “Senior”, “Inglés C1”).
- `type` (string) – Tipo (por ahora `CANDIDATE`).
- `created_at` (datetime) – Fecha de creación.

---

### 5.5 CandidateTag

**Descripción:**  
Tabla de relación N–N entre candidatos y tags.

**Campos:**

- `candidate_id` (FK → Candidate.id, PK parcial, int) – Candidato etiquetado.
- `tag_id` (FK → Tag.id, PK parcial, int) – Tag aplicado.
- `created_at` (datetime) – Fecha de creación de la relación.

**Relaciones clave:**

- N **Candidate** ↔ N **Tag** vía **CandidateTag**.

---

### 5.6 Attachment

**Descripción:**  
Archivos adjuntos de candidatos/aplicaciones (CV, portfolio, etc.).

**Campos:**

- `id` (PK, int) – Identificador.
- `tenant_id` (FK → Tenant.id, int) – Tenant dueño.
- `candidate_id` (FK → Candidate.id, int, opcional) – Candidato asociado.
- `job_application_id` (FK → JobApplication.id, int, opcional) – Aplicación asociada.
- `file_name` (string) – Nombre del archivo.
- `file_type` (string) – MIME type (ej. `application/pdf`).
- `file_size` (int) – Tamaño en bytes.
- `storage_url` (string) – Ruta en S3/Blob u otro storage.
- `is_cv` (bool) – Indica si es el CV principal.
- `uploaded_at` (datetime) – Fecha de subida.

**Relaciones clave:**

- `tenant_id` → **Tenant**.
- `candidate_id` → **Candidate`.
- `job_application_id` → **JobApplication**.

---

## 6. Entidades de privacidad y cumplimiento

### 6.1 ConsentLog

**Descripción:**  
Registro de consentimientos de tratamiento de datos (GDPR/LGPD básico).

**Campos:**

- `id` (PK, int) – Identificador.
- `candidate_id` (FK → Candidate.id, int) – Candidato que da el consentimiento.
- `version` (string) – Versión del texto legal aceptado.
- `consent_text` (text, opcional) – Copia del texto legal en el momento de aceptación.
- `ip_address` (string, opcional) – IP desde la que aceptó.
- `user_agent` (string, opcional) – User-Agent del navegador.
- `consented_at` (datetime) – Fecha/hora del consentimiento.

**Relaciones clave:**

- `candidate_id` → **Candidate**.

---

## 7. Resumen de relaciones clave

- **Tenant**  
  - 1 → N **User**, **Job**, **Candidate**, **Tag**, **EmailTemplate**, etc.

- **Job**  
  - 1 → N **JobStage**.  
  - 1 → N **JobApplication**.  

- **Candidate**  
  - 1 → N **JobApplication**, **Attachment**, **Note**, **EmailMessage**, **ConsentLog**.  
  - N ↔ N con **Tag** vía **CandidateTag**.  

- **JobApplication**  
  - 1 → N **ApplicationStageHistory**.  
  - 1 → N **Interview**.  
  - 1 → N **EmailMessage**.  
  - 1 → N **Note**.  
  - 1 → N **Attachment**.  

- **Interview**  
  - 1 → N **InterviewParticipant**.  
  - 1 → N **InterviewFeedback**.  

Este modelo cubre el **MVP funcional** que definimos:  
crear vacante → recibir candidatos → gestionar pipeline → coordinar entrevistas → decidir contratación, con trazabilidad, comunicación y privacidad básica.

# Arquitectura de Alto Nivel – LTI ATS en AWS (MVP)

Este documento describe, a alto nivel, la arquitectura propuesta para el **ATS LTI** desplegado sobre **Amazon Web Services (AWS)**, alineada con el MVP definido (crear vacante → recibir candidatos → gestionar pipeline → coordinar entrevistas → decidir contratación).

---

## 1. Vista General

El sistema se compone de los siguientes bloques principales:

1. **Usuarios y clientes**
   - Recruiters / HR / Hiring Managers / Admin Tenant.
   - Candidatos externos.

2. **Capa de entrega web (Frontend / Edge)**
   - **Amazon Route 53**: resolución DNS del dominio (ej. `ats.miempresa.com`).
   - **Amazon CloudFront**: CDN que cachea y entrega el frontend con baja latencia.
   - **Amazon S3 (Frontend Bucket)**: hosting estático de la aplicación web (SPA).

3. **Autenticación y gestión de identidad**
   - **Amazon Cognito (User Pool)**: gestión de usuarios internos, login, tokens JWT, recuperación de contraseña y grupos de roles.

4. **Capa de API Backend (Serverless)**
   - **Amazon API Gateway (HTTP API)**: punto de entrada para la API REST, validación de JWT de Cognito, limitación básica de peticiones y logging de accesos.
   - **AWS Lambda**: funciones serverless que implementan la lógica de negocio del ATS (vacantes, pipeline, candidatos, aplicaciones, entrevistas, comunicaciones, métricas básicas).

5. **Capa de datos**
   - **Amazon Aurora (PostgreSQL compatible)**: base de datos relacional multi-tenant para todas las entidades de dominio del ATS.
   - **Amazon S3 (Attachments Bucket)**: almacenamiento de CVs y otros adjuntos vinculados a candidatos y aplicaciones.

6. **Correo transaccional**
   - **Amazon SES (Simple Email Service)**: envío de emails transaccionales (confirmaciones de aplicación, invitaciones a entrevistas, rechazos, mensajes al candidato).

7. **Observabilidad y configuración**
   - **Amazon CloudWatch**: logs y métricas de Lambda y API Gateway, alarmas básicas.
   - (Opcional, pero recomendado) **AWS Systems Manager Parameter Store / AWS Secrets Manager**: almacenamiento de configuración sensible (credenciales, claves, parámetros).

---

## 2. Componentes y responsabilidades

### 2.1. Usuarios

- **Recruiters / HR / Hiring Managers / Admin Tenant**
  - Acceden a la interfaz completa del ATS (dashboard, vacantes, candidatos, entrevistas, reportes).
  - Se autentican mediante **Cognito**.
  - Usan el frontend web como cliente principal.

- **Candidatos**
  - Acceden a formularios de aplicación (públicos, sin login).
  - Reciben emails de confirmación, invitación a entrevista y estado del proceso (en fases posteriores).

---

### 2.2. Capa de entrega web

1. **Amazon Route 53**
   - Gestiona el dominio público.
   - Dirige el tráfico hacia **CloudFront**.

2. **Amazon CloudFront**
   - Distribuye el contenido del frontend (HTML, JS, CSS, imágenes) alojado en S3.
   - Reduce latencia y mejora disponibilidad.
   - Capa ideal para SSL/TLS (HTTPS) y caching.

3. **Amazon S3 – Frontend Bucket**
   - Aloja la SPA (por ejemplo, React/Next compilado a contenido estático).
   - CloudFront se configura con este bucket como **origen**.
   - El frontend se comunica con **API Gateway** usando HTTPS.

---

### 2.3. Autenticación – Amazon Cognito

- **Cognito User Pool**
  - Registro, login y gestión de credenciales de usuarios internos (recruiters, hiring managers, admins).
  - Emite tokens JWT que el frontend incluye en cada petición a **API Gateway**.
  - Permite definir grupos/roles para implementar autorización básica por rol en el backend.

---

### 2.4. API Backend – Serverless

1. **Amazon API Gateway**
   - Expone la **API REST** del ATS.
   - Valida los tokens JWT emitidos por Cognito.
   - Aplica throttling, logs de acceso y posibles validaciones básicas de entrada.
   - Enruta cada endpoint a la Lambda correspondiente.
π
2. **AWS Lambda (LTI Core Lambdas)**
   - Conjunto de funciones agrupadas lógicamente:
     - **Auth & Tenants**: alta/baja de tenants, usuarios, roles, vinculación con Cognito.
     - **Jobs & Pipeline**: creación/edición de vacantes, configuración de etapas, cambios de estado.
     - **Candidates & Applications**: alta de candidatos, aplicaciones, movimientos en el pipeline, notas.
     - **Interviews & Emails**: programación de entrevistas, registro de feedback, envío de emails vía SES.
   - Acceden a **Aurora** para datos estructurados y a **S3 Attachments** para ficheros.
   - Escriben logs y métricas en **CloudWatch**.

---

### 2.5. Capa de datos

1. **Amazon Aurora (PostgreSQL)**
   - Base de datos relacional multi-tenant.
   - Almacena el modelo de datos completo:
     - `Tenant`, `User`
     - `Job`, `JobStage`
     - `Candidate`, `JobApplication`, `ApplicationStageHistory`
     - `Interview`, `InterviewParticipant`, `InterviewFeedback`
     - `EmailTemplate`, `EmailMessage`
     - `Note`, `Tag`, `CandidateTag`
     - `Attachment` (metadatos) y `ConsentLog`.
   - Integrada con las Lambdas mediante drivers PostgreSQL y acceso controlado vía **IAM Roles/VPC**.

2. **Amazon S3 – Attachments Bucket**
   - Guarda CVs, cartas de presentación y otros documentos.
   - Aurora sólo almacena metadatos (nombre, tipo, URL de almacenamiento, tamaño, etc.).
   - Acceso controlado desde Lambda mediante roles IAM y, opcionalmente, URLs firmadas para descargas.

---

### 2.6. Correo transaccional – Amazon SES

- Las Lambdas del módulo de comunicación utiliza


