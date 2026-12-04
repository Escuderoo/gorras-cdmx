from django.urls import path
from . import views

app_name = 'catalogo'

urlpatterns = [
    path('', views.lista_gorras, name='lista_gorras'),
    path('categoria/<int:categoria_id>/', views.lista_gorras, name='gorras_por_categoria'),
    path('gorra/nueva/', views.crear_gorra, name='crear_gorra'),
    path('gorra/<int:pk>/editar/', views.editar_gorra, name='editar_gorra'),
    path('gorra/<int:pk>/eliminar/', views.eliminar_gorra, name='eliminar_gorra'),
]