#!/usr/bin/env python
# -*- coding: utf-8 -*- 

from estructura import *
import sys
from grafo import *

#####################################################################
#                  OPERACIONES DE CARGAS DE DATOS                   #
#####################################################################

def cargar_vuelos_grafo(grafo , archivo):
	"""Carga las aristas para un grafo no dirigido, cada aristas
	es la conexión mediando un vuelo de aeropuerto a aeropuerto
	siendo el peso de estas una tupla (precio,tiempo,cant_vuelos)"""
	with open (archivo,'r') as archivo_vuelos:
		for linea_actual in archivo_vuelos:

			linea_actual.rstrip('\n')
			linea_split = linea_actual.split(',')

			vuelo = Vuelo(linea_split[0] , linea_split[1] , linea_split[2] , linea_split[3] ,  linea_split[4] )
			tupla_vuelo = (int(vuelo.precio) , int(vuelo.tiempo_promedio) , int(vuelo.cant_vuelos_entre_aeropuertos))
			grafo.agregar_arista_no_dirigido(vuelo.aeropuerto1 , vuelo.aeropuerto2  , tupla_vuelo)

def cargar_aeropuertos_grafo(grafo , archivo , diccionario_vertices):
	"""Carga los vertices del grafo siendo estos aeropuertos"""

	with open (archivo,'r') as archivo_aeropuertos:
		for linea_actual in archivo_aeropuertos:

			linea_actual.rstrip('\n')
			linea_split = linea_actual.split(',')

			aeropuerto = Aeropuerto(linea_split[0] , linea_split[1] , linea_split[2] , linea_split[3])
			diccionario_vertices[aeropuerto.codigo_aeropuerto] = aeropuerto
			grafo.agregar_vertice(aeropuerto.codigo_aeropuerto)


def cargar_datos(grafo, nombre_arch_aeropuertos , nombre_arch_vuelos , diccionario_vertices):
	"""Recibe un archivo con vuelos y otro con aeropuertos y
	carga estos datos en un grafo"""

	cargar_aeropuertos_grafo(grafo , nombre_arch_aeropuertos , diccionario_vertices)
	cargar_vuelos_grafo(grafo , nombre_arch_vuelos)
