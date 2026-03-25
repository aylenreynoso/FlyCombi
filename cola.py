#!/usr/bin/env python
# -*- coding: utf-8 -*- 

class Cola(object):

    def __init__(self):
        """Se crea una lista que funcionará con invariante FIFO"""
        self.items = []
        self.cantidad = 0

    def esta_vacia(self):
        """Devuelve true si la cola está vacia, false en el caso contrario"""
        return self.cantidad == 0

    def desencolar(self):
        """Devuelve el primer elemento de la cola eliminándolo de esta.
        Si la cola está vacía devuelve None"""
        if(self.esta_vacia()): return None
        self.cantidad -=1
        return self.items.pop(0)

    def encolar(self, elemento):
        """Encola un elemento"""
        self.items.append(elemento)
        self.cantidad += 1

    def ver_primero(self):
        """Muestra el primer elemento que fue encolado
        Si la cola está vacía devuelve None"""
        if(self.esta_vacia()): return None
        return self.items[0]
