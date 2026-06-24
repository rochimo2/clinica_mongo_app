"""
Modelos de la base de datos NoSQL (MongoDB) usando MongoEngine.

Resumen de diseño:
- Embedding: Sucursal.consultorios, Paciente.obra_social,
  Paciente.historial_resumen (patrón híbrido) y
  HistorialClinico.receta_embebida.
- Linking (ReferenceField): Medico -> Sucursal, Turno -> Medico/Paciente/
  Sucursal, HistorialClinico -> Medico/Paciente.
- Baja lógica: ningún documento se elimina físicamente. Todas las
  colecciones tienen el campo `activo`; el "delete" de cada CRUD solo
  setea `activo = False`.
"""

from datetime import datetime

from mongoengine import (
    BooleanField,
    DateField,
    DateTimeField,
    Document,
    EmailField,
    EmbeddedDocument,
    EmbeddedDocumentField,
    IntField,
    ListField,
    ReferenceField,
    StringField,
)


class BajaLogicaMixin:
    """Provee el comportamiento común de baja lógica para los Document."""

    def dar_de_baja(self):
        self.activo = False
        self.save()

    def reactivar(self):
        self.activo = True
        self.save()


# ---------------------------------------------------------------------------
# Embebidos
# ---------------------------------------------------------------------------

class ObraSocial(EmbeddedDocument):
    nombre = StringField(max_length=150)
    plan = StringField(max_length=50)
    numero_afiliado = StringField(max_length=50)


class HistorialResumen(EmbeddedDocument):
    """Patrón híbrido: resumen redundante embebido en Paciente."""

    cantidad_atenciones = IntField(default=0)
    fecha_ultima_visita = DateTimeField(null=True)
    ultimo_diagnostico = StringField(max_length=300, null=True)


class RecetaEmbebida(EmbeddedDocument):
    medicamento = StringField(max_length=200)
    frecuencia = StringField(max_length=200)


# ---------------------------------------------------------------------------
# Colecciones principales
# ---------------------------------------------------------------------------

class Sucursal(Document, BajaLogicaMixin):
    nombre = StringField(max_length=200, required=True)
    direccion = StringField(max_length=300)
    telefono = StringField(max_length=50)
    consultorios = ListField(StringField(max_length=150))
    activo = BooleanField(default=True)

    meta = {"collection": "sucursales"}

    def __str__(self):
        return self.nombre


class Medico(Document, BajaLogicaMixin):
    nombre = StringField(max_length=200, required=True)
    especialidad = StringField(max_length=150)
    matricula = StringField(max_length=50)
    email = EmailField()
    sucursal_id = ReferenceField(Sucursal)
    activo = BooleanField(default=True)

    meta = {"collection": "medicos"}

    def __str__(self):
        return self.nombre


class Paciente(Document, BajaLogicaMixin):
    dni = StringField(max_length=20, required=True, unique=True)
    nombre = StringField(max_length=200, required=True)
    fecha_nacimiento = DateField()
    telefono = StringField(max_length=50)
    obra_social = EmbeddedDocumentField(ObraSocial)
    historial_resumen = EmbeddedDocumentField(
        HistorialResumen, default=HistorialResumen
    )
    activo = BooleanField(default=True)

    meta = {"collection": "pacientes"}

    def __str__(self):
        return f"{self.nombre} (DNI {self.dni})"

    def actualizar_resumen_historial(self, fecha_atencion, diagnostico):
        """Mantiene actualizado el resumen embebido (patrón híbrido)."""
        self.historial_resumen.cantidad_atenciones += 1
        self.historial_resumen.fecha_ultima_visita = fecha_atencion
        self.historial_resumen.ultimo_diagnostico = diagnostico
        self.save()


class Turno(Document, BajaLogicaMixin):
    ESTADOS = (
        ("pendiente", "Pendiente"),
        ("confirmado", "Confirmado"),
        ("cancelado", "Cancelado"),
        ("atendido", "Atendido"),
    )

    medico_id = ReferenceField(Medico, required=True)
    paciente_id = ReferenceField(Paciente, required=True)
    sucursal_id = ReferenceField(Sucursal, required=True)
    fecha_hora = DateTimeField(required=True)
    estado = StringField(choices=ESTADOS, default="pendiente")
    activo = BooleanField(default=True)

    meta = {"collection": "turnos"}

    def __str__(self):
        return f"Turno {self.fecha_hora} - {self.estado}"

    def cancelar(self):
        """Cancelación de turno: baja lógica + cambio de estado."""
        self.estado = "cancelado"
        self.activo = False
        self.save()


class HistorialClinico(Document, BajaLogicaMixin):
    fecha_atencion = DateTimeField(required=True, default=datetime.utcnow)
    paciente_id = ReferenceField(Paciente, required=True)
    medico_id = ReferenceField(Medico, required=True)
    diagnostico = StringField(max_length=300)
    observaciones = StringField()
    receta_embebida = EmbeddedDocumentField(RecetaEmbebida)
    activo = BooleanField(default=True)

    meta = {"collection": "historial_clinico"}

    def __str__(self):
        return f"Atención {self.fecha_atencion} - {self.diagnostico}"
