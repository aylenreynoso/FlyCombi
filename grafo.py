#!/usr/bin/env python
# -*- coding: utf-8 -*-

import random

class Grafo(object):

    def __init__(self):
        """Implementación de Grafo con diccionario de diccionario_aeropuertos
        las clave agregadas a este seran los vertices del grafo,
        cuando se quiera generar una arista se buscara el vertice y como valor se
        generará un segundo diccionario con el adyacente como clave y
        el peso de la arista como valor"""
        self.vertices = {}

    def agregar_vertice(self, vertice):
        """Se agrega un vertice dado si este no está en el grafo"""
        if vertice in self.vertices:
            return
        self.vertices[vertice] = {}

    def eliminar_vertice(self, vertice):
        """Si el vertice existe en el grafo se lo elimina junto con
        las aristas que lo unen a otros vertices"""
        if vertice1 not in self.vertices:
            return

        for v in self.vertices[vertice].keys():
            del self.vertices[v][vertice]

        del self.vertices[vertice]

    def agregar_arista_dirigido(self, vertice1, vertice2 , peso):
        """Si ambos vertices existen en el grafo se agrega una arista
        con el peso especificado que une a vertice1 con vertice2"""
        if vertice1 not in self.vertices:
            return
        if vertice2 not in self.vertices:
            return
        self.vertices[vertice1][vertice2] = peso

    def eliminar_arista_dirigido(self, vertice1, vertice2):
        """Si los vertices existe en el grafo se elimina la arista unen
        a vértice1 con vertice2"""
        if vertice1 not in self.vertices:
            return
        if vertice2 not in self.vertices:
            return

        del self.vertices[vertice1][vertice2]

    def agregar_arista_no_dirigido(self, vertice1, vertice2 , peso):
        """Si ambos vertices existen en el grafo se agrega una arista
        con el peso especificado que une a vertice1 con vertice2
        y viceversa"""

        self.vertices[vertice1][vertice2] = peso
        self.vertices[vertice2][vertice1] = peso

    def eliminar_arista_no_dirigido(self, vertice1, vertice2):
        """Si los vertices existe en el grafo se elimina la arista unen
        a vértice1 con vertice2 y viceversa"""
        if vertice1 not in self.vertices:
            return
        if vertice2 not in self.vertices:
            return

        del self.vertices[vertice1][vertice2]
        del self.vertices[vertice2][vertice1]

    def vertice_aleatorio(self):
        '''Devuelve un vertice aleatorio perteneciente al grafo,
        si el grafo está vacio devuelve None'''
        if len(self.vertices) == 0: return None
        return random.choice(list(self.vertices.keys()))

    def obtener_vertices(self):
        """Devuelve una lista con todos los vertices del grafo"""
        return list(self.vertices)

    def vertice_pertenece(self, vertice):
        """Devuelve True si el vertice esta en el grafo, False en
        caso contrario."""
        return (vertice in self.vertices.keys())

    def obtener_adyacentes(self, vertice):
        """Si el vertice existe en el grafo devuelve una lista
        con los vertices adyacentes al dado, devuelve una lista vacia si
        el vértice no existe o este no tiene adyacentes"""

        if vertice in self.vertices:
            return list(self.vertices[vertice])
        return []

    def vertices_estan_conectados(self, vertice1, vertice2):
        """Si ambos vertices existen en el grafo devuelve True si los
        vertices son adyacentes, devuelve False si los vertices no estan
        en el grafo o no estan conectados"""

        if vertice1 not in self.vertices:
            return False
        if vertice2 not in self.vertices:
            return False

        return (vertice2 in self.vertices[vertice1])

    def cantidad_vertices(self):
        """Devuelve la cantidad de vertices del grafo"""
        return len(self.vertices.keys())

    def peso_arista(self, vertice1, vertice2):
        """Devuelve el peso de la arista entre vertice1 y vertice2,
        si no existe la arista se devuelve None"""
        return self.vertices[vertice1][vertice2]


    def cantidad_aristas(self):
        """Devuelve la cantidad de vertices del grafo"""
        cant_aristas = 0
        visitados =[]
        for v in self.obtener_vertices():
            visitados.append(v)
            for w in  self.obtener_adyacentes(v):
                if w not in visitados:
                    cant_aristas += 1

        return cant_aristas
