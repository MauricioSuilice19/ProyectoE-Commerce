"""
URL configuration for proyecto project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/5.2/topics/http/urls/
Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  path('', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.urls import include, path
    2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
"""
from django.contrib import admin
from django.urls import path
from .view import saludo, despedida, damefecha,edad # Importamos la vista que creamos en view.py
urlpatterns = [
    path('admin/', admin.site.urls),
    path('saludo/', saludo), # la url puede ser cualquiera, osea respete lo que puse en el view.py que es Saludo pero puede ser cualquiera
    path ('gg/', despedida), #ruta despedida. cada cambio se debe actualizar el import.
    path ('fecha/', damefecha), #ruta fecha
    path ("edades/<int:edad>/<int:anio>", edad) #cuando se trata de algo "matematico como sumas o resta, etc se debe especificar el tipo de dato que se va a recibir"
]
