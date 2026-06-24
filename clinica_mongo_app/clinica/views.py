from django.contrib import messages
from django.http import Http404
from django.shortcuts import redirect, render

from .forms import (
    HistorialClinicoForm,
    MedicoForm,
    PacienteForm,
    SucursalForm,
    TurnoForm,
)
from .models import (
    HistorialClinico,
    Medico,
    ObraSocial,
    Paciente,
    RecetaEmbebida,
    Sucursal,
    Turno,
)


def get_document_or_404(document_cls, pk):
    try:
        return document_cls.objects.get(id=pk)
    except Exception:
        raise Http404(f"{document_cls.__name__} no encontrado")


def home(request):
    return render(request, "clinica/home.html")


# ---------------------------------------------------------------------------
# Sucursales
# ---------------------------------------------------------------------------

def sucursal_list(request):
    mostrar_inactivos = request.GET.get("inactivos") == "1"
    qs = Sucursal.objects() if mostrar_inactivos else Sucursal.objects(activo=True)
    return render(
        request,
        "clinica/sucursal_list.html",
        {"objetos": qs.order_by("nombre"), "mostrar_inactivos": mostrar_inactivos},
    )


def sucursal_form(request, pk=None):
    instancia = get_document_or_404(Sucursal, pk) if pk else None
    if request.method == "POST":
        form = SucursalForm(request.POST)
        if form.is_valid():
            if instancia is None:
                instancia = Sucursal()
            instancia.nombre = form.cleaned_data["nombre"]
            instancia.direccion = form.cleaned_data["direccion"]
            instancia.telefono = form.cleaned_data["telefono"]
            instancia.consultorios = form.consultorios_lista()
            instancia.save()
            messages.success(request, "Sucursal guardada correctamente.")
            return redirect("sucursal_list")
    else:
        inicial = {}
        if instancia:
            inicial = {
                "nombre": instancia.nombre,
                "direccion": instancia.direccion,
                "telefono": instancia.telefono,
                "consultorios": "\n".join(instancia.consultorios or []),
            }
        form = SucursalForm(initial=inicial)
    return render(
        request,
        "clinica/sucursal_form.html",
        {"form": form, "instancia": instancia},
    )


def sucursal_detail(request, pk):
    instancia = get_document_or_404(Sucursal, pk)
    return render(request, "clinica/sucursal_detail.html", {"instancia": instancia})


def sucursal_baja(request, pk):
    instancia = get_document_or_404(Sucursal, pk)
    instancia.dar_de_baja()
    messages.success(request, "Sucursal dada de baja (baja lógica).")
    return redirect("sucursal_list")


def sucursal_reactivar(request, pk):
    instancia = get_document_or_404(Sucursal, pk)
    instancia.reactivar()
    messages.success(request, "Sucursal reactivada.")
    return redirect("sucursal_list")


# ---------------------------------------------------------------------------
# Médicos
# ---------------------------------------------------------------------------

def medico_list(request):
    mostrar_inactivos = request.GET.get("inactivos") == "1"
    qs = Medico.objects() if mostrar_inactivos else Medico.objects(activo=True)
    return render(
        request,
        "clinica/medico_list.html",
        {"objetos": qs.order_by("nombre"), "mostrar_inactivos": mostrar_inactivos},
    )


def medico_form(request, pk=None):
    instancia = get_document_or_404(Medico, pk) if pk else None
    if request.method == "POST":
        form = MedicoForm(request.POST)
        if form.is_valid():
            if instancia is None:
                instancia = Medico()
            instancia.nombre = form.cleaned_data["nombre"]
            instancia.especialidad = form.cleaned_data["especialidad"]
            instancia.matricula = form.cleaned_data["matricula"]
            instancia.email = form.cleaned_data["email"]
            instancia.sucursal_id = Sucursal.objects.get(id=form.cleaned_data["sucursal"])
            instancia.save()
            messages.success(request, "Médico guardado correctamente.")
            return redirect("medico_list")
    else:
        inicial = {}
        if instancia:
            inicial = {
                "nombre": instancia.nombre,
                "especialidad": instancia.especialidad,
                "matricula": instancia.matricula,
                "email": instancia.email,
                "sucursal": str(instancia.sucursal.id) if instancia.sucursal_id else None,
            }
        form = MedicoForm(initial=inicial)
    return render(
        request,
        "clinica/medico_form.html",
        {"form": form, "instancia": instancia},
    )


def medico_detail(request, pk):
    instancia = get_document_or_404(Medico, pk)
    return render(request, "clinica/medico_detail.html", {"instancia": instancia})


def medico_baja(request, pk):
    instancia = get_document_or_404(Medico, pk)
    instancia.dar_de_baja()
    messages.success(request, "Médico dado de baja (cese de actividad).")
    return redirect("medico_list")


def medico_reactivar(request, pk):
    instancia = get_document_or_404(Medico, pk)
    instancia.reactivar()
    messages.success(request, "Médico reactivado.")
    return redirect("medico_list")


# ---------------------------------------------------------------------------
# Pacientes
# ---------------------------------------------------------------------------

def paciente_list(request):
    mostrar_inactivos = request.GET.get("inactivos") == "1"
    qs = Paciente.objects() if mostrar_inactivos else Paciente.objects(activo=True)
    return render(
        request,
        "clinica/paciente_list.html",
        {"objetos": qs.order_by("nombre"), "mostrar_inactivos": mostrar_inactivos},
    )


def paciente_form(request, pk=None):
    instancia = get_document_or_404(Paciente, pk) if pk else None
    if request.method == "POST":
        form = PacienteForm(request.POST)
        if form.is_valid():
            if instancia is None:
                instancia = Paciente()
            instancia.dni = form.cleaned_data["dni"]
            instancia.nombre = form.cleaned_data["nombre"]
            instancia.fecha_nacimiento = form.cleaned_data["fecha_nacimiento"]
            instancia.telefono = form.cleaned_data["telefono"]
            instancia.obra_social = ObraSocial(
                nombre=form.cleaned_data["obra_social_nombre"],
                plan=form.cleaned_data["obra_social_plan"],
                numero_afiliado=form.cleaned_data["obra_social_numero_afiliado"],
            )
            instancia.save()
            messages.success(request, "Paciente guardado correctamente.")
            return redirect("paciente_list")
    else:
        inicial = {}
        if instancia:
            obra_social = instancia.obra_social or ObraSocial()
            inicial = {
                "dni": instancia.dni,
                "nombre": instancia.nombre,
                "fecha_nacimiento": instancia.fecha_nacimiento,
                "telefono": instancia.telefono,
                "obra_social_nombre": obra_social.nombre,
                "obra_social_plan": obra_social.plan,
                "obra_social_numero_afiliado": obra_social.numero_afiliado,
            }
        form = PacienteForm(initial=inicial)
    return render(
        request,
        "clinica/paciente_form.html",
        {"form": form, "instancia": instancia},
    )


def paciente_detail(request, pk):
    instancia = get_document_or_404(Paciente, pk)
    return render(request, "clinica/paciente_detail.html", {"instancia": instancia})


def paciente_baja(request, pk):
    instancia = get_document_or_404(Paciente, pk)
    instancia.dar_de_baja()
    messages.success(request, "Paciente dado de baja (baja lógica).")
    return redirect("paciente_list")


def paciente_reactivar(request, pk):
    instancia = get_document_or_404(Paciente, pk)
    instancia.reactivar()
    messages.success(request, "Paciente reactivado.")
    return redirect("paciente_list")


# ---------------------------------------------------------------------------
# Turnos
# ---------------------------------------------------------------------------

def turno_list(request):
    mostrar_inactivos = request.GET.get("inactivos") == "1"
    qs = Turno.objects() if mostrar_inactivos else Turno.objects(activo=True)
    return render(
        request,
        "clinica/turno_list.html",
        {"objetos": qs.order_by("-fecha_hora"), "mostrar_inactivos": mostrar_inactivos},
    )


def turno_form(request, pk=None):
    instancia = get_document_or_404(Turno, pk) if pk else None
    if request.method == "POST":
        form = TurnoForm(request.POST)
        if form.is_valid():
            if instancia is None:
                instancia = Turno()
            instancia.medico_id = Medico.objects.get(id=form.cleaned_data["medico"])
            instancia.paciente_id = Paciente.objects.get(id=form.cleaned_data["paciente"])
            instancia.sucursal_id = Sucursal.objects.get(id=form.cleaned_data["sucursal"])
            instancia.fecha_hora = form.cleaned_data["fecha_hora"]
            instancia.estado = form.cleaned_data["estado"]
            instancia.save()
            messages.success(request, "Turno guardado correctamente.")
            return redirect("turno_list")
    else:
        inicial = {}
        if instancia:
            inicial = {
                "medico": str(instancia.medico_id.id) if instancia.medico else None,
                "paciente": str(instancia.paciente_id.id) if instancia.paciente else None,
                "sucursal": str(instancia.sucursal_id.id) if instancia.sucursal else None,
                "fecha_hora": instancia.fecha_hora,
                "estado": instancia.estado,
            }
        form = TurnoForm(initial=inicial)
    return render(
        request,
        "clinica/turno_form.html",
        {"form": form, "instancia": instancia},
    )


def turno_detail(request, pk):
    instancia = get_document_or_404(Turno, pk)
    return render(request, "clinica/turno_detail.html", {"instancia": instancia})


def turno_cancelar(request, pk):
    """Cancelación de turno = baja lógica (estado=cancelado, activo=False)."""
    instancia = get_document_or_404(Turno, pk)
    instancia.cancelar()
    messages.success(request, "Turno cancelado (baja lógica).")
    return redirect("turno_list")


def turno_reactivar(request, pk):
    instancia = get_document_or_404(Turno, pk)
    instancia.estado = "pendiente"
    instancia.activo = True
    instancia.save()
    messages.success(request, "Turno reactivado.")
    return redirect("turno_list")


# ---------------------------------------------------------------------------
# Historial Clínico
# ---------------------------------------------------------------------------

def historial_list(request):
    mostrar_inactivos = request.GET.get("inactivos") == "1"
    qs = HistorialClinico.objects() if mostrar_inactivos else HistorialClinico.objects(activo=True)
    return render(
        request,
        "clinica/historial_list.html",
        {"objetos": qs.order_by("-fecha_atencion"), "mostrar_inactivos": mostrar_inactivos},
    )


def historial_form(request, pk=None):
    instancia = get_document_or_404(HistorialClinico, pk) if pk else None
    if request.method == "POST":
        form = HistorialClinicoForm(request.POST)
        if form.is_valid():
            if instancia is None:
                instancia = HistorialClinico()
            instancia.fecha_atencion = form.cleaned_data["fecha_atencion"]
            instancia.paciente_id = Paciente.objects.get(id=form.cleaned_data["paciente"])
            instancia.medico_id = Medico.objects.get(id=form.cleaned_data["medico"])
            instancia.diagnostico = form.cleaned_data["diagnostico"]
            instancia.observaciones = form.cleaned_data["observaciones"]
            instancia.receta_embebida = RecetaEmbebida(
                medicamento=form.cleaned_data["receta_medicamento"],
                frecuencia=form.cleaned_data["receta_frecuencia"],
            )
            instancia.save()

            # Patrón híbrido: se actualiza el resumen embebido en Paciente.
            instancia.paciente_id.actualizar_resumen_historial(
                fecha_atencion=instancia.fecha_atencion,
                diagnostico=instancia.diagnostico,
            )

            messages.success(request, "Atención registrada correctamente.")
            return redirect("historial_list")
    else:
        inicial = {}
        if instancia:
            receta = instancia.receta_embebida or RecetaEmbebida()
            inicial = {
                "fecha_atencion": instancia.fecha_atencion,
                "paciente": str(instancia.paciente_id.id) if instancia.paciente_id else None,
                "medico": str(instancia.medico_id.id) if instancia.medico_id else None,
                "diagnostico": instancia.diagnostico,
                "observaciones": instancia.observaciones,
                "receta_medicamento": receta.medicamento,
                "receta_frecuencia": receta.frecuencia,
            }
        form = HistorialClinicoForm(initial=inicial)
    return render(
        request,
        "clinica/historial_form.html",
        {"form": form, "instancia": instancia},
    )


def historial_detail(request, pk):
    instancia = get_document_or_404(HistorialClinico, pk)
    return render(request, "clinica/historial_detail.html", {"instancia": instancia})


def historial_baja(request, pk):
    instancia = get_document_or_404(HistorialClinico, pk)
    instancia.dar_de_baja()
    messages.success(request, "Registro de historial dado de baja (baja lógica).")
    return redirect("historial_list")


def historial_reactivar(request, pk):
    instancia = get_document_or_404(HistorialClinico, pk)
    instancia.reactivar()
    messages.success(request, "Registro de historial reactivado.")
    return redirect("historial_list")
