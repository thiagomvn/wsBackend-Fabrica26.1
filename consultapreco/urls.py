from django.urls import path
from . import views

urlpatterns = [
    path('models-by-brand/', views.obter_modelos_por_id_marca, name='obter_modelos_por_id_marca'),
    path('carros/', views.ListaCarrosView.as_view(), name='lista_carros'),
]