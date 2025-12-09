from django.http import HttpResponse
import datetime
from django.template import Template, Context

class Persona(object):
    def __init__(self, nombre, apellido):
        self.nombre=nombre
        self.apellido=apellido

def saludo(request): # Primera vista 
        p1=Persona("Luca", "Suilice")
        #nombre = "Luca"
        #apellido = "Suilice"

        temasDelCurso=["","Plantillas", "Modelos", "Formularios", "Vistas", "Despliegue"]

        fecha_ahora= datetime.datetime.now()

        doc_externo = open("C:/Users/LUCAS/Documents/ProgVisual/ProyectoE-Commerce/proyecto/proyecto/Plantillas/miplantilla.html")
        plt = Template(doc_externo.read())
        doc_externo.close()
        ctx = Context({"nombre_persona": p1.nombre, "apellido_persona": p1.apellido, "fecha_actual": fecha_ahora, "temas":temasDelCurso} )
            #Usamos el metodo "Diccionario" // Clave : Valor || se usa p1 por la variable de la clase Persona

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