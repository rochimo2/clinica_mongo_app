# Clínica MongoDB App

Este proyecto usa Django para la interfaz y MongoDB Atlas para los datos de negocio.

## Configuración requerida

La aplicación carga la conexión a MongoDB desde el archivo `.env` en la raíz del proyecto.

### Crear el archivo .env en la raiz del proyecto
Usando los nombres de variables que estan en el archivo.env.example y los datos que estan en variables.txt

### Variables necesarias
```
MONGODB_URI=mongodb+srv://<usuario>:<contraseña>@<cluster>.mongodb.net/?retryWrites=true&w=majority
MONGODB_DB=<nombre_de_base_de_datos>
```

## Conclusión

La comunicación cliente-servidor en este proyecto presentó un desafío particular: Django está diseñado para hablar con bases relacionales mediante su ORM, pero acá la base de dastos es MongoDB Atlas, accedido a través de la red mediante una URI de conexión (MONGODB_URI). Esto obligó a desacoplar dos capas que normalmente van juntas en Django: las tablas internas del framework (sesiones, mensajes) siguen en SQLite, mientras que las colecciones de negocio (sucursales, médicos, pacientes, turnos, historial clínico) se comunican con un servidor remoto distinto, gestionado por MongoEngine como intermediario.


Se eligió hacer el backend en Python con Django como framework por tener experiencia previa, donde los modelos se definen como tablas con filas, claves foráneas y joins. Acá ese enfoque cambia de raíz: en vez de definir tablas relacionadas por claves foráneas, los modelos se definen como documentos, y hay que decidir explícitamente si los datos relacionados van embebidos dentro del mismo documento (como ObraSocial dentro de Paciente) o referenciados entre colecciones (como Turno apuntando a Medico, Paciente y Sucursal). Esa decisión de modelado en MongoDB hay que pensarla activamente para cada relación.