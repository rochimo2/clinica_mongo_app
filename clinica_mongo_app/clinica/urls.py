from django.urls import path

from . import views

urlpatterns = [
    path("", views.home, name="home"),

    # Sucursales
    path("sucursales/", views.sucursal_list, name="sucursal_list"),
    path("sucursales/nueva/", views.sucursal_form, name="sucursal_create"),
    path("sucursales/<str:pk>/", views.sucursal_detail, name="sucursal_detail"),
    path("sucursales/<str:pk>/editar/", views.sucursal_form, name="sucursal_update"),
    path("sucursales/<str:pk>/baja/", views.sucursal_baja, name="sucursal_baja"),
    path("sucursales/<str:pk>/reactivar/", views.sucursal_reactivar, name="sucursal_reactivar"),

    # Médicos
    path("medicos/", views.medico_list, name="medico_list"),
    path("medicos/nuevo/", views.medico_form, name="medico_create"),
    path("medicos/<str:pk>/", views.medico_detail, name="medico_detail"),
    path("medicos/<str:pk>/editar/", views.medico_form, name="medico_update"),
    path("medicos/<str:pk>/baja/", views.medico_baja, name="medico_baja"),
    path("medicos/<str:pk>/reactivar/", views.medico_reactivar, name="medico_reactivar"),

    # Pacientes
    path("pacientes/", views.paciente_list, name="paciente_list"),
    path("pacientes/nuevo/", views.paciente_form, name="paciente_create"),
    path("pacientes/<str:pk>/", views.paciente_detail, name="paciente_detail"),
    path("pacientes/<str:pk>/editar/", views.paciente_form, name="paciente_update"),
    path("pacientes/<str:pk>/baja/", views.paciente_baja, name="paciente_baja"),
    path("pacientes/<str:pk>/reactivar/", views.paciente_reactivar, name="paciente_reactivar"),

    # Turnos
    path("turnos/", views.turno_list, name="turno_list"),
    path("turnos/nuevo/", views.turno_form, name="turno_create"),
    path("turnos/<str:pk>/", views.turno_detail, name="turno_detail"),
    path("turnos/<str:pk>/editar/", views.turno_form, name="turno_update"),
    path("turnos/<str:pk>/cancelar/", views.turno_cancelar, name="turno_cancelar"),
    path("turnos/<str:pk>/reactivar/", views.turno_reactivar, name="turno_reactivar"),

    # Historial Clínico
    path("historial/", views.historial_list, name="historial_list"),
    path("historial/nuevo/", views.historial_form, name="historial_create"),
    path("historial/<str:pk>/", views.historial_detail, name="historial_detail"),
    path("historial/<str:pk>/editar/", views.historial_form, name="historial_update"),
    path("historial/<str:pk>/baja/", views.historial_baja, name="historial_baja"),
    path("historial/<str:pk>/reactivar/", views.historial_reactivar, name="historial_reactivar"),
]
