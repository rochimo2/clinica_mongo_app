"""
Forms manuales (django.forms.Form) ya que los Document de MongoEngine
no son compatibles con django.forms.ModelForm.
"""

from django import forms

from .models import Medico, Sucursal


class SucursalForm(forms.Form):
    nombre = forms.CharField(max_length=200)
    direccion = forms.CharField(max_length=300, required=False)
    telefono = forms.CharField(max_length=50, required=False)
    consultorios = forms.CharField(
        required=False,
        widget=forms.Textarea(attrs={"rows": 3}),
        help_text="Un consultorio por línea.",
    )

    def consultorios_lista(self):
        texto = self.cleaned_data.get("consultorios", "") or ""
        return [linea.strip() for linea in texto.splitlines() if linea.strip()]


class MedicoForm(forms.Form):
    nombre = forms.CharField(max_length=200)
    especialidad = forms.CharField(max_length=150, required=False)
    matricula = forms.CharField(max_length=50, required=False)
    email = forms.EmailField(required=False)
    sucursal = forms.ChoiceField(choices=[])

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.fields["sucursal"].choices = [
            (str(s.id), s.nombre) for s in Sucursal.objects(activo=True)
        ]


class PacienteForm(forms.Form):
    dni = forms.CharField(max_length=20)
    nombre = forms.CharField(max_length=200)
    fecha_nacimiento = forms.DateField(
        required=False, widget=forms.DateInput(attrs={"type": "date"})
    )
    telefono = forms.CharField(max_length=50, required=False)
    obra_social_nombre = forms.CharField(max_length=150, required=False, label="Obra social")
    obra_social_plan = forms.CharField(max_length=50, required=False, label="Plan")
    obra_social_numero_afiliado = forms.CharField(
        max_length=50, required=False, label="N° de afiliado"
    )


class TurnoForm(forms.Form):
    medico = forms.ChoiceField(choices=[])
    paciente = forms.ChoiceField(choices=[])
    sucursal = forms.ChoiceField(choices=[])
    fecha_hora = forms.DateTimeField(
        widget=forms.DateTimeInput(attrs={"type": "datetime-local"})
    )
    estado = forms.ChoiceField(choices=[])

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        from .models import Paciente, Turno

        self.fields["medico"].choices = [
            (str(m.id), m.nombre) for m in Medico.objects(activo=True)
        ]
        self.fields["paciente"].choices = [
            (str(p.id), f"{p.nombre} (DNI {p.dni})") for p in Paciente.objects(activo=True)
        ]
        self.fields["sucursal"].choices = [
            (str(s.id), s.nombre) for s in Sucursal.objects(activo=True)
        ]
        self.fields["estado"].choices = Turno.ESTADOS


class HistorialClinicoForm(forms.Form):
    fecha_atencion = forms.DateTimeField(
        widget=forms.DateTimeInput(attrs={"type": "datetime-local"})
    )
    paciente = forms.ChoiceField(choices=[])
    medico = forms.ChoiceField(choices=[])
    diagnostico = forms.CharField(max_length=300, required=False)
    observaciones = forms.CharField(widget=forms.Textarea(attrs={"rows": 3}), required=False)
    receta_medicamento = forms.CharField(max_length=200, required=False, label="Medicamento")
    receta_frecuencia = forms.CharField(max_length=200, required=False, label="Frecuencia")

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        from .models import Paciente

        self.fields["paciente"].choices = [
            (str(p.id), f"{p.nombre} (DNI {p.dni})") for p in Paciente.objects(activo=True)
        ]
        self.fields["medico"].choices = [
            (str(m.id), m.nombre) for m in Medico.objects(activo=True)
        ]
