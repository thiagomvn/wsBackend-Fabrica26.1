import requests
from django.shortcuts import render
from .models import Carro
from django.views.generic import FormView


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
    

    

    