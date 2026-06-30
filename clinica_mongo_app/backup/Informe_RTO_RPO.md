# Bloque 2 – Mecanismo de Backups y Resguardo

## Script CLI

Se incluyen dos versiones equivalentes del script de respaldo para Windows:

- `backup_tpi.ps1` (PowerShell, recomendado)
- `backup_tpi.bat` (CMD, alternativa)

Ambos scripts:

1. Crean, con ruta relativa, la carpeta `resguardos_tpi` en el mismo directorio donde se ejecuta el script.
2. Dentro de ella, generan una subcarpeta con la fecha y hora actual (formato `AAAA-MM-DD_HH-MM-SS`).
3. Ejecutan `mongodump` apuntando al cluster `centromedico.wnigonu.mongodb.net` de MongoDB Atlas, descargando un dump completo de la base `centro_medico` (las 5 colecciones: sucursales, medicos, pacientes, turnos, historial_clinico) dentro de esa subcarpeta con fecha.
4. Informan en consola si el proceso finalizó con éxito o con error, usando el código de salida del comando.

Se utiliza el usuario `read_only` (de solo lectura) ya generado en la Parte 1, ya que `mongodump` solo necesita permisos de lectura sobre la base.

## Análisis RTO / RPO

**RPO (Recovery Point Objective – Punto Objetivo de Recuperación):**
Indica cuánta información se puede llegar a perder en caso de una falla, medida en tiempo desde el último backup válido. En nuestro esquema, el script se ejecuta de forma manual (o programable como tarea del Programador de Tareas de Windows) una vez por día. Por lo tanto, el RPO actual del sistema es de aproximadamente **24 horas**: si el cluster fallara justo antes de generar el backup del día, se perdería como máximo un día de turnos, atenciones e historiales clínicos cargados. Para un sistema clínico real, este RPO sería insuficiente, y se recomendaría complementar con los backups continuos automáticos que ofrece MongoDB Atlas (Continuous Backup / Point-in-Time Recovery) para llevar el RPO a minutos en lugar de horas.

**RTO (Recovery Time Objective – Tiempo Objetivo de Recuperación):**
Indica cuánto tiempo se tarda en restaurar el servicio luego de una falla. En nuestro caso, la restauración se realizaría con `mongorestore` apuntando el dump más reciente de `resguardos_tpi` hacia un nuevo cluster (o el mismo, una vez recuperado). El tiempo depende del volumen de datos (en este TPI, mínimo, por tratarse de datos de prueba) y del ancho de banda de subida hacia Atlas. Para el tamaño actual del dataset, el RTO estimado es de **pocos minutos**; en un entorno productivo con mayor volumen de historiales clínicos, este tiempo crecería en función del tamaño del dump y debería medirse con pruebas de restauración periódicas (simulacros de disaster recovery).

En síntesis, la estrategia de backup local con `mongodump` es adecuada como resguardo adicional y de bajo costo, pero en un entorno de producción real (datos sensibles de salud) debería combinarse con las herramientas nativas de Atlas para reducir el RPO a un nivel aceptable para historias clínicas.

## Conclusión breve

El mayor desafío al implementar la comunicación cliente-servidor fue **configurar correctamente la cadena de conexión** (usuario, contraseña, nombre de la base y parámetros de la URI) y validarla contra el listado de IPs autorizadas en Atlas (Network Access), ya que un solo carácter mal escrito en el connection string, o una IP no habilitada, impide cualquier operación CRUD aunque el código de la aplicación esté correcto. También resultó clave separar con claridad responsabilidades: la aplicación (Django + MongoEngine) gestiona las consultas de negocio respetando siempre el filtro de baja lógica (`activo: true`), mientras que el backup vía `mongodump` opera a nivel infraestructura, por fuera del código de la app, conectándose directamente al cluster con credenciales de solo lectura. Esta separación ayuda a entender que la persistencia de los datos y su resguardo son responsabilidades distintas dentro del flujo cliente-servidor.
