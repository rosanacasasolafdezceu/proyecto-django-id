from django.urls import path

from . import views

urlpatterns = [
    # Página de inicio de la aplicación.
    path('', views.home, name='home'),

    # Indicadores I+D
    path('indicadores/', views.indicadores, name='indicadores'),

    # Relación gasto-investigadores
    path('relacion/', views.relacion_gasto_investigadores, name='relacion'),

    # Relación inversión-innovación
    path('inversion-innovacion/', views.inversion_innovacion, name='inversion_innovacion'),

    # Inversión empresarial y pública
    path('inversion-publica-privada/', views.inversion_publica_privada, name='inversion_publica_privada'),

    # Personal investigador en I+D
    path('personal-id/', views.personal_id, name='personal_id'),

    # Evolución de la inversión privada por país
    path('evolucion-inversion-privada/', views.evolucion_inversion_privada, name='evolucion_inversion_privada'),
]