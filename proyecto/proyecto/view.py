from django.http import HttpResponse
import datetime
from django.template import Template, Context


def saludo(request): # Primera vista 
        
        nombre = "Luca"
        apellido = "Suilice"
        fecha_ahora= datetime.datetime.now()

        doc_externo = open("C:/Users/LUCAS/Documents/ProgVisual/ProyectoE-Commerce/proyecto/proyecto/Plantillas/miplantilla.html")
        plt = Template(doc_externo.read())
        doc_externo.close()
        ctx = Context({"nombre_persona": nombre, "apellido_persona": apellido, "fecha_actual": fecha_ahora} )
            #Usamos el metodo "Diccionario" // Clave : Valor 

        documento = plt.render(ctx)
        return HttpResponse(documento)

def despedida(request): # Segunda vista
    return HttpResponse("documento")
def damefecha(request):
    fecha_actual= datetime.datetime.now()
    return HttpResponse("documento")

def edad(request,edad,anio):

    #edadActual = 22
    periodo = anio - 2025
    edadFutura = edad + periodo
    documento = "<html><body><h2>En el año %s tendras %s años"%(anio, edadFutura)
    return HttpResponse(documento)