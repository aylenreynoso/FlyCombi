#!/usr/bin/env python
# -*- coding: utf-8 -*-

from grafo import *
from carga_datos import *
from comandos import *
import sys

### FUNCIONES AUXILIARES ###

def buscar_codigo_ciudad(diccionario , ciudad):
    for i in diccionario.keys():
        if ciudad in diccionario[i].ciudad:
            return i

def lista_codigos_ciudades(diccionario , ciudad):
    lista = []
    for i in diccionario.keys():
        if ciudad in diccionario[i].ciudad:
            lista.append(i)
    return lista

def concatenar_formato(lista, separador):
    contador = 1
    cadena = ""
    for elem in lista:
        if contador < len(lista):
            cadena = cadena + elem + separador
            contador = contador + 1
    cadena = cadena + elem
    return cadena

#----------------------------------------------

def main():

    LISTAR_OP = "listar_operaciones"
    CAMINO_MAS = "camino_mas"
    CAMINO_ESC = "camino_escalas"
    CENTRALIDAD = "centralidad"
    NUEVA_AERO = "nueva_aerolinea"
    VACACIONES = "vacaciones"
    BARATO = "barato"
    RAPIDO = "rapido"
    PRECIO = 0
    TIEMPO = 1
    CANT_VUELOS = 2

    cant_param = len(sys.argv)
    if(cant_param != 3): return

    grafo = Grafo()
    diccionario_aeropuertos = {}
    cargar_datos(grafo , sys.argv[1] , sys.argv[2] , diccionario_aeropuertos)

    comando = sys.stdin.readline().rstrip('\n')

    argumentos = comando.split(',')
    cant_comandos = len(argumentos)
    if(cant_comandos > 1):
        separados2 = argumentos[0].split(' ')
        comando = separados2[0]
        if len(separados2) == 3:
            argumentos[0] = separados2[1] + " " + separados2[2]
        else:
            argumentos[0] = separados2[1]
        cant_argumentos = len(argumentos)
    else:
        separados = comando.split(' ')
        comando = separados[0]
        if(len(separados) >= 3):
            argumentos = separados[1] + " " + separados[2];
        elif len(separados) == 1:
            argumentos = separados[0]
        else:
            argumentos = separados[1]
        cant_argumentos = 1

    if(comando == LISTAR_OP):

        print("{}\n{}\n{}\n{}\n{}".format(CAMINO_MAS, CAMINO_ESC, CENTRALIDAD, NUEVA_AERO ,VACACIONES ))
        return

    elif(comando == CAMINO_MAS):
        if(cant_argumentos == 3):

            heap = []
            lista_origenes = lista_codigos_ciudades(diccionario_aeropuertos , argumentos[1])
            lista_destinos = lista_codigos_ciudades(diccionario_aeropuertos , argumentos[2])

            if(argumentos[0] == BARATO):

                for origen in lista_origenes:
                    for destino in lista_destinos:
                        recorrido , costo = camino_minimo(grafo , origen , destino , PRECIO)
                        Hq.heappush(heap , (costo , recorrido))
                recorrido_final = Hq.heappop(heap)
                print(concatenar_formato(recorrido_final[1]," -> "))

            elif(argumentos[0] == RAPIDO):

                for origen in lista_origenes:
                    for destino in lista_destinos:
                        recorrido , costo = camino_minimo(grafo , origen , destino , TIEMPO)
                        tupla = (costo , recorrido)
                        Hq.heappush(heap , tupla)
                recorrido_final = Hq.heappop(heap)
                print(concatenar_formato(recorrido_final[1]," -> "))
            return

    elif(comando == CAMINO_ESC):
        if(cant_argumentos == 2):

            heap = []
            lista_origenes = lista_codigos_ciudades(diccionario_aeropuertos , argumentos[0])
            lista_destinos = lista_codigos_ciudades(diccionario_aeropuertos , argumentos[1])

            for origen in lista_origenes:
                for destino in lista_destinos:
                    recorrido , escalas = camino_escalas(grafo , origen , destino)
                    Hq.heappush(heap , (escalas , recorrido))
            recorrido_final = Hq.heappop(heap)

            print(concatenar_formato(recorrido_final[1]," -> "))
            return

    elif(comando == CENTRALIDAD):
        if(cant_argumentos == 1):

            lista_centrales = centralidad(grafo , argumentos , CANT_VUELOS)
            lista_centrales.reverse()
            print(concatenar_formato(lista_centrales,", "))
            return

    elif(comando == NUEVA_AERO):
        if(cant_argumentos == 1):
            nueva_aerolinea(grafo, argumentos, PRECIO)
            print ("OK")
            return

    elif(comando == VACACIONES):
        if(cant_argumentos == 2):

            lista = []
            origenes = lista_codigos_ciudades(diccionario_aeropuertos , argumentos[0])

            for origen in origenes:
                camino = vacaciones(grafo, origen, int(argumentos[1]))
                if (len(camino)>0):
                    print(concatenar_formato(camino," -> "))
                    break

            return
    return

main()
