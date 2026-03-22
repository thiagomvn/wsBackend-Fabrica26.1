import requests
from django.shortcuts import render
from django.http import JsonResponse
from .models import Carro
from django.views.generic import FormView, ListView
from .forms import CarroForm


FIPE_HEADERS = {
    "Authorization": "Bearer eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9.eyJ1c2VySWQiOiI2ODQwMjhiOS03Y2FiLTQ1NGQtYWI3Ni00MDBiZDg5NTllMmMiLCJlbWFpbCI6InRoaWFnb212bm5AZ21haWwuY29tIiwiaWF0IjoxNzc0MTE1MTIzfQ.Hn7zITOPYae46T64KWlGcS851nkXUwgPc3rAaanZGfU",
    "accept": "application/json",
    "content_type": "application/json"
}


def consultar_data(request):
    response = requests.get("https://fipe.parallelum.com.br/api/v2/references", headers=FIPE_HEADERS)
    data = response.json()
    codigo_data_atual = data[0]['code']
    return codigo_data_atual


def obter_modelos_por_id_marca(request):
    # Obtém modelos por ID da marca
    brand_id = request.GET.get('brand_id')
    if not brand_id:
        return JsonResponse({'error': 'brand_id necessário'}, status=400)
    
    try:
        url = f"https://fipe.parallelum.com.br/api/v2/cars/brands/{brand_id}/models"
        response = requests.get(url, headers=FIPE_HEADERS)
        if response.status_code == 200:
            models = response.json()
            return JsonResponse({'models': models}, safe=False)
        else:
            return JsonResponse({'error': 'Falha ao buscar modelos'}, status=500)
    except Exception as e:
        return JsonResponse({'error': str(e)}, status=500)


class ListaCarrosView(ListView):
    model = Carro
    template_name = "consultapreco/lista_carros.html"
    context_object_name = "carros"


    

    