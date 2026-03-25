#!/usr/bin/env python
# -*- coding: utf-8 -*- 

#####################################################################
#             ESTRUCTURAS DE ALMACENAMIENTO DE DATOS                #
#####################################################################

class Aeropuerto(object):

	def __init__(self, ciudad , codigo_aeropuerto , latitud , longitud): 	#creo estructura de un aeropuerto
		self.latitud = latitud 		#float
		self.longitud = longitud 	#float
		self.ciudad = ciudad
		self.codigo_aeropuerto = codigo_aeropuerto
		#self.adyacentes = []

class Vuelo(object):

	def __init__(self , aeropuerto1 , aeropuerto2 , tiempo_promedio , precio , cant_vuelos_entre_aeropuertos): #creo estructura de un vuelo
		self.aeropuerto1 = aeropuerto1
		self.aeropuerto2 = aeropuerto2
		self.tiempo_promedio = tiempo_promedio
		self.precio = precio
		self.cant_vuelos_entre_aeropuertos = cant_vuelos_entre_aeropuertos
