from django.shortcuts import render
from .services import get_data_from_api

def my_wiew(request):
    api_url="http://127.0.0.1:8282/todos/api"
    posts=get_data_from_api(api_url)
    return render(request,'core/lista.html',{"posts":posts})


