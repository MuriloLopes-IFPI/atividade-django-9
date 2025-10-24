from django.shortcuts import render
from django.http import HttpResponse

# Create your views here.


def download(request, nome, ext):
    arquivo = f"{nome}.{ext}"
    return HttpResponse(f"Baixando: {arquivo}")
