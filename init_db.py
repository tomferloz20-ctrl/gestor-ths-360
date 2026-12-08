import sqlite3

DB_NAME = "ths_360.db"

conn = sqlite3.connect(DB_NAME)
cur = conn.cursor()

cur.execute("""
CREATE TABLE IF NOT EXISTS ocupaciones (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    codigo_cuoc TEXT NOT NULL,
    cargo TEXT NOT NULL,
    nivel_formacion TEXT NOT NULL
)
""")

cur.execute("""
CREATE TABLE IF NOT EXISTS validaciones (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    documento TEXT NOT NULL,
    cargo TEXT NOT NULL,
    modalidad TEXT NOT NULL,
    rethus_ok INTEGER NOT NULL,
    estado TEXT NOT NULL
)
""")

cur.execute("DROP TABLE IF EXISTS politicas")

cur.execute("""
CREATE TABLE politicas (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    eje TEXT NOT NULL,
    norma TEXT NOT NULL,
    resumen TEXT NOT NULL,
    accion_th TEXT NOT NULL,
    pdf_archivo TEXT NOT NULL,
    subcolecciones TEXT,
    que_es TEXT,
    para_que TEXT,
    por_que TEXT,
    como_se_hace TEXT,
    responsables TEXT,
    evidencias TEXT,
    infografia TEXT
)
""")

politicas_seed = [
    (
        "Política Nacional de Talento Humano (THS)",
        "Resolución 1444 de 2025 · Ley 1164 de 2007 · Ley Estatutaria 1751 de 2015",
        "Hoja de ruta nacional (2025–2035) para planear, formar, distribuir equitativamente y garantizar trabajo digno en el THS.",
        "Alinear el Plan Estratégico de Talento Humano con los 6 ejes de la Resolución 1444 de 2025, cerrar brechas y soportar auditorías.",
        "Resolucion 1444 de 2025.pdf|Ley 1164 de 2007.pdf|ley 1751 de 2015.pdf",
        "Marco Normativo Base | Planes Nacionales de Desarrollo THS | Lineamientos Estratégicos",
        "Es la hoja de ruta nacional de política pública (Resolución 1444 de 2025, articulada con la Ley 1164 de 2007 y la Ley Estatutaria 1751 de 2015) que orienta la gestión, formación, distribución y condiciones laborales del talento humano en salud en Colombia entre 2025 y 2035 bajo seis ejes estratégicos: gobernabilidad y gobernanza, disponibilidad, distribución equitativa (con énfasis en zonas rurales), formación, formación continua y condiciones de trabajo digno.",
        "Para estandarizar competencias, formalizar el empleo, fortalecer la capacidad instalada y alinear los lineamientos nacionales con la disponibilidad, perfiles y distribución del personal según las necesidades reales de atención de la población.",
        "Porque sin una política articulada se perpetúan brechas de personal, inequidades territoriales (especialmente en zonas rurales o dispersas), deficiencias en la actualización de competencias, sobrecarga asistencial y precarización laboral que afectan la calidad, oportunidad y seguridad de la atención.",
        "Identificar los lineamientos y seis ejes de la Resolución 1444 de 2025 (junto con Ley 1164 de 2007 y Ley Estatutaria 1751 de 2015) aplicables a la institución.|Contrastar la situación actual del talento humano (capacidad instalada, demanda de servicios, brechas, distribución, formación y modalidades de vinculación) frente a dichos ejes.|Definir acciones, metas y planes (incluyendo trabajo digno/formalización y formación continua) coherentes con la planeación institucional.|Hacer seguimiento periódico, reportar avances y documentar soportes para auditoría y control institucional.",
        "Nivel Nacional: Ministerio de Salud y Protección Social (con liderazgo de la Dirección de Desarrollo del THS en seguimiento/articulación y recepción de informes bienales en la Oficina Asesora de Planeación y Estudios Sectoriales) y Consejo Nacional de THS / Consejo Nacional de Salud según corresponda.|Nivel Territorial e Institucional: Secretarías de salud (departamentales, distritales y municipales), IPS, EPS/aseguradoras, entidades formadoras, agremiaciones/sociedades científicas y demás actores según sus competencias y planes (como planes de formalización laboral y reportes).",
        "Plan Estratégico de Talento Humano, matriz de brechas y suficiencia de personal, soportes de formalización/condiciones laborales y actas o informes de seguimiento.",
        "img/info_eje1_politica.png"
    ),
    (
        "Políticas de Educación en THS",
        "Relación Docencia-Servicio · Decreto 2376 de 2010 · Decreto 780 de 2016 · Acuerdo 273 de 2021",
        "Regulación de la calidad académica, relación docencia-servicio, pertinencia de programas y cupos de formación en salud.",
        "Verificar convenios docencia-servicio vigentes, cupos de práctica y condiciones de seguridad para estudiantes y residentes.",
        "docencia_servicio.pdf|Decreto 2376 de 2010.pdf|Decreto 780 de 2016.pdf|acuerdo-273-de-2021.pdf|modelo-evaluacion-docencia-servicio-consenso-men-ddths-despacho.pdf|Listado-escenarios-practica-formativa-concepto-favorable-docencia.pdf|plan-practicas-formativas-v041021.pdf",
        "Relación Docencia-Servicio | Pertinencia y Calidad Educativa | Acuerdos Interministeriales (Salud-Educación)",
        "Es el conjunto de normas y directrices que regulan cómo se forman los trabajadores de la salud y cómo se articulan las instituciones educativas con los escenarios de práctica clínica o comunitaria mediante la relación docencia-servicio.",
        "Para asegurar que la formación responda a las necesidades reales de salud del país, que las prácticas formativas se realicen en condiciones seguras y éticas, y que exista coherencia entre la capacidad instalada y los cupos de estudiantes.",
        "Porque una formación desarticulada o prácticas sin control afectan la seguridad del paciente, saturan servicios asistenciales o generan perfiles que no coinciden con lo que requiere el sistema de salud.",
        "Verificar que los convenios docencia-servicio estén vigentes antes de recibir estudiantes o residentes.|Coordinar con las áreas asistenciales y las instituciones educativas la capacidad de los servicios y cupos de rotación.|Garantizar supervisión docente, inducción en seguridad del paciente y bioseguridad/SG-SST.|Registrar rotaciones, planes de mejora y soportes de convenios para auditorías de habilitación y calidad.",
        "Nivel Nacional y Sectorial: Ministerio de Salud y Protección Social y Ministerio de Educación Nacional (mediante instancias y acuerdos interministeriales, como la Comisión Intersectorial para el THS y comités docencia-servicio).|Nivel Operativo e Institucional: Instituciones de Educación Superior (IES) y de Educación para el Trabajo y el Desarrollo Humano (ETDH), junto con las IPS/ESE (Gerencia, Subdirección Asistencial, Comité Docencia-Servicio y Gestión del Talento Humano).",
        "Convenios docencia-servicio vigentes, cronogramas/cupos aprobados, actas del comité docencia-servicio y soportes de inducción/seguridad del paciente.",
        "img/info_eje2_educacion.png"
    ),
    (
        "Políticas de Competencias en THS",
        "Marco Nacional de Cualificaciones (MNC) · Áreas de Cualificación · Resolución 1359 de 2023",
        "Definición de perfiles profesionales, técnicos, auxiliares, marcos de cualificaciones y evaluación de competencias.",
        "Estructurar manuales de funciones por competencias, validar idoneidad técnica y ejecutar planes de capacitación continua.",
        "articles-363488_recurso_31.pdf|Descripciones Areas de Cualificación.pdf|Resolucion 1359 de 2023.pdf",
        "Perfiles y Competencias por Profesión | Marco Nacional de Cualificaciones (MNC) | Guías de Evaluación de Competencias",
        "Son las directrices que determinan los conocimientos, habilidades y actitudes (saber, saber hacer y ser) exigidos a cada perfil del sector salud en articulación con el Marco Nacional de Cualificaciones.",
        "Para garantizar que cada trabajador desempeñe funciones acordes con su nivel de formación y cualificación, mejorando la calidad asistencial y administrativa.",
        "Porque asignar funciones sin claridad de competencias aumenta el riesgo de error clínico o administrativo, dificulta la evaluación objetiva y limita el desarrollo profesional.",
        "Identificar el perfil y nivel de cualificación requerido para cada cargo.|Ajustar los manuales de funciones y criterios de selección al perfil de competencias.|Aplicar evaluaciones de desempeño y detectar brechas de capacitación.|Ejecutar y medir planes de educación continua y entrenamiento específico.",
        "Ministerio de Salud y Protección Social, Ministerio de Educación / instancias del MNC.|Dirección de Talento Humano, líderes de procesos asistenciales y administrativos, y comités de capacitación/evaluación.",
        "Manuales de funciones basados en competencias, matrices de brechas de capacitación, registros de evaluación y certificados de formación continua.",
        "img/info_eje3_competencias.png"
    ),
    (
        "Políticas de Especialidades en THS",
        "Ley 1917 de 2018 · Sistema Nacional de Residencias Médicas · Resoluciones 1872/2019, 059/2020, 1052/2020 y 1053/2020",
        "Regulación de posgrados médico-quirúrgicos, residencias, disponibilidad de especialistas y convalidación/homologación.",
        "Planear necesidades de especialistas, gestionar convenios de residencias y verificar títulos/convalidaciones en la vinculación.",
        "Ley 1917 de 2018.pdf|abece-sistema-nacional-residencias-medicas-snrm.pdf|manual-operativo-sistema-nal-residencias-medicas-vf.pdf|Resolución No. 059 de 2020.pdf|Resolución No. 1052 de 2020.pdf|Resolución No. 1053 de 2020.pdf|Resolución No. 1872 de 2019.pdf",
        "Sistema Nacional de Residencias Médicas | Oferta y Demanda de Especialistas | Homologación y Convalidación",
        "Es el marco normativo que regula la formación de especialistas y subespecialistas médico-quirúrgicos, las condiciones de los residentes y los mecanismos de oferta, distribución y convalidación de títulos.",
        "Para ampliar la disponibilidad de especialistas en áreas y regiones deficitarias, dignificar las residencias médicas y asegurar la validez legal de las especialidades.",
        "Porque la escasez o mala distribución de especialistas genera demoras críticas en la atención, remisiones evitables y dificultades para sostener servicios de mediana y alta complejidad.",
        "Identificar las especialidades críticas requeridas según el portafolio de servicios y brechas territoriales.|Verificar condiciones y convenios cuando se reciban médicos residentes.|Validar títulos de especialidad y resoluciones de convalidación cuando aplique.|Hacer seguimiento a la cobertura de turnos y disponibilidad de especialistas.",
        "Ministerio de Salud y Protección Social, Ministerio de Educación Nacional y universidades con programas de posgrado.|Gerencia, Dirección Médica, Talento Humano y comités académicos/asistenciales de las IPS.",
        "Soporte de títulos y convalidaciones, convenios/cronogramas de residentes y análisis de cobertura de especialidades.",
        "img/info_eje4_especialidades.png"
    ),
    (
        "Políticas de ReTHUS (Registro Único)",
        "Ley 1164 de 2007 · Lineamientos ReTHUS · Directorio de Inscripción SISPRO",
        "Lineamientos del Registro Único Nacional del Talento Humano en Salud, validación de habilitación y Servicio Social Obligatorio.",
        "Validar en ReTHUS el estado y autorización de todo profesional/ocupación antes de contratar y archivar el soporte.",
        "abece-registro-unico-nal-talento-humano-rethus-20160104.pdf|directorio-entidades-inscripcion-rethus.pdf|Ley 1164 de 2007.pdf",
        "Normativa y Manuales ReTHUS | Servicio Social Obligatorio (SSO) | Validación y Ejercicio Profesional",
        "Es el registro oficial del Estado colombiano en SISPRO que consolida la información de quienes cumplen los requisitos legales para ejercer una profesión u ocupación en salud, incluyendo el Servicio Social Obligatorio cuando aplica. Sirve para verificar la habilitación legal del talento humano y prevenir el ejercicio ilegal; se usa consultando en SISPRO con el documento del profesional, revisando su estado activo/autorización y guardando el soporte en su hoja de vida.",
        "Para verificar de forma confiable si un profesional o trabajador de la salud está habilitado legalmente para ejercer, cumplió el SSO (si aplica) y no presenta novedades que impidan su vinculación.",
        "Porque vincular personal sin verificación en ReTHUS expone a sanciones legales, hallazgos en auditorías de habilitación y riesgos graves para la seguridad de los pacientes.",
        "Solicitar el documento de identidad del aspirante o colaborador.|Ingresar a la consulta pública de ReTHUS en SISPRO (o usar el acceso directo desde Gestor THS 360).|Verificar nombre, profesión/ocupación, estado del registro y fecha/autorización.|Guardar el pantallazo o constancia de consulta en la carpeta de hoja de vida y repetir controles periódicos.",
        "Ministerio de Salud y Protección Social (administración en SISPRO) y entidades territoriales/colegios autorizados para reporte/inscripción.|Analistas o coordinadores de Talento Humano y procesos de selección/contratación de las IPS.",
        "Constancia o pantallazo fechado de consulta en ReTHUS archivado en la hoja de vida y lista de chequeo pre-contractual.",
        "img/info_eje5_rethus.png"
    ),
    (
        "Políticas de Contratación y Condiciones Laborales",
        "Ley 1438 de 2011 · Decreto 1072 de 2015 (SG-SST) · Resolución 1444 de 2025 · Res. 1344 de 2026",
        "Formalización laboral, trabajo decente, remuneración justa, seguridad y salud en el trabajo e incentivos en zonas dispersas.",
        "Promover vinculación formal y justa, cumplir normas de seguridad social y SG-SST y gestionar incentivos o bienestar.",
        "ley_1438_2011.pdf|Decreto 1072 de 2015.pdf|Resolucion 1444 de 2025.pdf|res-1344-28oct2026.pdf",
        "Formalización y Vinculación | Seguridad y Salud en el Trabajo (SST) | Incentivos y Zonas Dispersas",
        "Es el conjunto de normas y lineamientos orientados a garantizar condiciones de trabajo digno, estabilidad, remuneración justa, afiliación integral a seguridad social y entornos laborales seguros y saludables para el THS.",
        "Para reducir la tercerización irregular y la precarización laboral, proteger la salud física y mental del personal y mejorar la retención en los equipos de trabajo.",
        "Porque las condiciones laborales precarias o inseguras aumentan el ausentismo, la rotación, el desgaste profesional (burnout) y los riesgos laborales y asistenciales.",
        "Definir la modalidad de contratación conforme a la naturaleza del cargo y la normatividad vigente.|Verificar afiliación completa a salud, pensión, ARL y caja de compensación antes del inicio de labores.|Articular inducción, EPP, vacunación y protocolos con el SG-SST.|Implementar planes de bienestar, incentivos y seguimiento a condiciones laborales.",
        "Ministerio del Trabajo, Ministerio de Salud y Protección Social y ARL.|Gerencia, Talento Humano, área jurídica/compras y responsable del SG-SST en cada institución.",
        "Contratos, afiliaciones vigentes a Seguridad Social, soportes de inducción/EPP/SG-SST y planes de formalización o bienestar.",
        "img/info_eje6_contratacion.png"
    ),
    (
        "Políticas del Observatorio de THS",
        "Decreto 654 de 2021 · Guía OTHS · Reporte de Disponibilidad y Estudio THS",
        "Gestión del conocimiento, indicadores sectoriales, boletines estadísticos, oferta/demanda y análisis de brechas.",
        "Consultar indicadores y boletines del Observatorio para analizar brechas, comparar rotación/densidad y sustentar decisiones.",
        "Decreto 654 de 2021.pdf|Guia-observatorio-talento-humano-Salud-oths.pdf|Reporte-Disponibilidad-Talento-Humano-en-Salud.pdf|Estudio-sobre-la-situacion-del-Talento-Humano-Esp.pdf",
        "Informes y Boletines Estadísticos | Metodologías de Seguimiento | Estudios de Oferta y Demanda",
        "Son los lineamientos y productos técnicos del Observatorio de Talento Humano en Salud que recolectan, analizan y divulgan información sobre disponibilidad, distribución, formación, brechas y condiciones del THS.",
        "Para contar con evidencia estadística confiable que oriente la planeación de talento humano, la identificación de brechas y la toma de decisiones institucionales y territoriales.",
        "Porque decidir sin datos actualizados sobre oferta, demanda y brechas lleva a sobreestimar o subestimar necesidades de personal y a perder oportunidades de mejora.",
        "Consultar los boletines, tableros e informes de oferta, demanda y brechas del Observatorio de THS.|Comparar los indicadores internos de la institución (plantilla, rotación, disponibilidad de perfiles) con el contexto territorial.|Utilizar estos análisis como insumo para la planeación de cargos, formación y retención.|Reportar oportunamente la información solicitada por los sistemas sectoriales cuando aplique.",
        "Ministerio de Salud y Protección Social (Observatorio de Talento Humano en Salud / SISPRO).|Planeación, Talento Humano y gerencia de IPS, ESE, EPS y secretarías de salud.",
        "Análisis comparativo de brechas/indicadores, reportes de información solicitados y soportes de planeación basados en datos.",
        "img/info_eje7_observatorio.png"
    ),
    (
        "OCUPACOL (Clasificación de Ocupaciones)",
        "Clasificación Única de Ocupaciones para Colombia (CUOC 2023, 2025 y 2026) · DANE / MSPS",
        "Estándares de clasificación ocupacional, denominaciones estandarizadas, códigos y equivalencias laborales en salud.",
        "Homologar nombres y códigos de cargos con OCUPACOL/CUOC en manuales de funciones, nómina y reportes oficiales.",
        "documento-clasificacion-unica-ocupaciones-colombia-CUOC-2026.pdf|documento-clasificacion-unica-ocupaciones-colombia-CUOC-2025.pdf|documento-clasificacion-unica-ocupaciones-colombia-CUOC-2023.pdf",
        "Catálogo de Ocupaciones en Salud | Tablas de Homologación (CIUO / OCUPACOL) | Manuales de Aplicación",
        "Es el estándar de clasificación ocupacional para el sector salud en Colombia, articulado con la Clasificación Única de Ocupaciones (CUOC/CIUO), que organiza y codifica las ocupaciones según funciones, nivel de cualificación y área de desempeño. Sirve para unificar denominaciones de cargos, ordenar manuales de funciones y lograr reportes consistentes; se usa identificando el cargo, ubicando su código y equivalencia en el catálogo/tablas de homologación y aplicándolo en manuales, nómina y reportes.",
        "Para estandarizar las denominaciones y códigos de los cargos en salud, facilitar la homologación con la CUOC y asegurar coherencia en los registros y reportes administrativos.",
        "Porque la falta de estandarización en los nombres y códigos de cargos genera confusión en perfiles, inconsistencias salariales y errores en los reportes estadísticos y de talento humano.",
        "Identificar el cargo asistencial o administrativo a clasificar o actualizar.|Consultar el catálogo de ocupaciones y las tablas de homologación CUOC / OCUPACOL.|Asignar el código y denominación estándar verificando funciones y nivel de cualificación.|Actualizar manuales de funciones, nómina y reportes institucionales con la codificación homologada.",
        "Ministerio de Salud y Protección Social, DANE / Ministerio del Trabajo (en articulación con CUOC).|Talento Humano, Planeación, Nómina y áreas administrativas de las entidades del sector salud.",
        "Tabla de homologación interna de cargos, manual de funciones actualizado con codificación estándar y reportes consistentes.",
        "img/info_eje8_ocupacol.png"
    )
]

cur.executemany("""
INSERT INTO politicas (
    eje, norma, resumen, accion_th, pdf_archivo,
    subcolecciones, que_es, para_que, por_que, como_se_hace, responsables, evidencias, infografia
) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
""", politicas_seed)

conn.commit()
conn.close()
print("Base de datos actualizada con múltiples PDFs por eje.")