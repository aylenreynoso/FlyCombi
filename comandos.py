#!/usr/bin/env python
# -*- coding: utf-8 -*-

from grafo import *
from cola import *
import heapq as Hq
INFINITO = 99999999999999

##########################################################################
#                        FUNCIONES AUXILIARES                            #
##########################################################################

def exportar_archivo_ruta(grafo , ruta_archivo):
    visitados = []
    with open(ruta_archivo, "w") as new_file:

        for vertice in grafo.obtener_vertices():
            for vecino in grafo.obtener_adyacentes(vertice):
                tupla_ady = (vertice , vecino)
                tupla_ady2 = (vecino , vertice)
                if tupla_ady in visitados: continue
                else:
                    visitados.append(tupla_ady)
                    visitados.append(tupla_ady2)
                    tupla = grafo.peso_arista(vertice , vecino)
                    new_file.write("{},{},{},{},{}\n".format(vertice,vecino,str(tupla[0]),str(tupla[1]),str(tupla[2])))
    return

def comparar(elemento):
    return (elemento[0])

def ordenar_vertices(grafo, distancias):
    vertices = []
    for vertice in grafo.obtener_vertices():
        if distancias[vertice] == INFINITO:
            continue
        vertices.append((distancias[vertice],vertice));
    vertices.sort(key=comparar,reverse=True)
    return vertices

def reconstruir_ciclo(padre, inicio, fin):

    if len(padre) == 0: return []
    resultado = []
    v = fin
    while not v == None:
        resultado.append(v)
        v = padre[v]
    resultado.reverse()
    return resultado

def dfs_vacaciones (grafo, visitados, n , vertice, inicio, largo_recorrido):
    visitados.append(vertice)

    if n == 0:
        visitados.remove(vertice)
        if vertice in grafo.obtener_adyacentes(inicio):
            visitados.append(vertice)
            return visitados
        else:
            return []

    for v in grafo.obtener_adyacentes(vertice):

        if v not in visitados:
            recorrido = dfs_vacaciones(grafo, visitados, n-1, v, inicio, largo_recorrido)
            if (len(recorrido) == largo_recorrido):
                return recorrido
    visitados.remove(vertice)
    return []

def bfs(grafo, origen):

    visitados = []
    padres = {}
    orden = {}
    cola = Cola()
    visitados.append(origen)
    padres[origen] = None
    orden[origen] = 0
    cola.encolar(origen)

    while not cola.esta_vacia():
        v = cola.desencolar()
        for w in grafo.obtener_adyacentes(v):
            if w not in visitados:
                visitados.append(w)
                padres[w] = v
                orden[w] = orden[v] + 1
                cola.encolar(w)
    return padres, orden

def prim(grafo, pos_modo):
    origen = grafo.vertice_aleatorio()
    visitados = []
    visitados.append(origen)
    heap = []
    for vecino in grafo.obtener_adyacentes(origen):
        pesos_arista = grafo.peso_arista(origen , vecino)
        Hq.heappush(heap , (pesos_arista[pos_modo] , origen, vecino))
    arbol = Grafo()
    for v in grafo.obtener_vertices():
        arbol.agregar_vertice(v)

    cantidad_aristas = 0
    while cantidad_aristas < (len(grafo.obtener_vertices()) - 1):

        (peso,v, w) = Hq.heappop(heap)
        if w in visitados: continue
        arbol.agregar_arista_no_dirigido(v, w,grafo.peso_arista(v, w))
        visitados.append(w)

        cantidad_aristas += 1
        for x in grafo.obtener_adyacentes(w):
            if x not in visitados:
                peso_arista = grafo.peso_arista(w , x)
                Hq.heappush(heap,(peso_arista[pos_modo], w, x))
    return arbol

def dijkstra(grafo , inicio ,pos_modo):

    distancia = {}
    padre = {}
    visitados = []
    for vertice in grafo.obtener_vertices():
        distancia[vertice] = INFINITO
    distancia[inicio] = 0
    padre[inicio] = None
    heap = []
    visitados = []
    Hq.heappush(heap , (distancia[inicio] , inicio))

    while not len(heap) == 0:
        desencolado = Hq.heappop(heap)
        vertice = desencolado[1]
        if vertice in visitados:
            continue
        visitados.append(vertice)

        for vecino in grafo.obtener_adyacentes(vertice):
            tupla = grafo.peso_arista(vertice , vecino)
            if pos_modo == 2:
                if vecino not in visitados and ((distancia[vertice] + 1/float(tupla[pos_modo])) < distancia[vecino]):
                    distancia[vecino] = distancia[vertice] + 1/float(tupla[pos_modo])
                    padre[vecino] = vertice
                    Hq.heappush(heap , (distancia[vecino] , vecino))
            else:
                if vecino not in visitados and ((distancia[vertice] + tupla[pos_modo]) < distancia[vecino]):
                    distancia[vecino] = distancia[vertice] + tupla[pos_modo]
                    padre[vecino] = vertice
                    Hq.heappush(heap , (distancia[vecino] , vecino))

    return padre , distancia

def top_k(cent, cantidad ):

    heap = []
    centros = []
    for tupla in cent.items():
        centros.append(tupla)

    for i in range (0, int(cantidad)):
        actual = centros[i]
        Hq.heappush(heap , (actual[1] , actual[0]))

    for i in range (int(cantidad), len(centros)):
        actual = centros[i]
        if (actual[1] > heap[1][0]): #elemento actual mayor al minimo del heap
            Hq.heappop(heap)[1]
            Hq.heappush(heap , (actual[1] , actual[0]))

    k_centrales = []
    while (len(heap)!= 0):
        k_centrales.append(Hq.heappop(heap)[1])

    return k_centrales

def betweeness_centrality(grafo, pos_modo):
    cent = {}

    for v in grafo.obtener_vertices(): cent[v] = 0
    for v in grafo.obtener_vertices():

        padre, distancia = dijkstra(grafo, v, pos_modo)
        cent_aux = {}
        for w in grafo.obtener_vertices(): cent_aux[w] = 0
        vertices_ordenados = ordenar_vertices(grafo, distancia)

        for vertice in vertices_ordenados:
            w = vertice[1]
            if (w == v): continue
            cent_aux[padre[w]] = cent_aux[padre[w]] + 1
            cent_aux[padre[w]] = cent_aux[padre[w]] + cent_aux[w]

        for w in grafo.obtener_vertices():
            if w == v: continue
            cent[w] = cent[w] + cent_aux[w]
    return cent

##########################################################################
#                             COMANDOS                                   #
##########################################################################

def vacaciones(grafo, inicio, n):

    visitados = []
    recorrido = dfs_vacaciones (grafo, visitados, n-1 , inicio, inicio, n)
    if(len(recorrido) == n):
        recorrido.append(inicio)

    return recorrido

def camino_escalas(grafo, inicio, fin):

    padre , orden = bfs(grafo , inicio)
    recorrido_final = reconstruir_ciclo(padre , inicio , fin)

    return recorrido_final , orden[fin]

def nueva_aerolinea(grafo, ruta, pos_modo):

    mst = prim(grafo, pos_modo)
    exportar_archivo_ruta(mst,ruta)
    return

def camino_minimo(grafo , inicio , fin , pos_modo):

    padre , distancia = dijkstra(grafo , inicio, pos_modo)
    recorrido_final = reconstruir_ciclo(padre , inicio , fin)

    costo = 0
    for i in range(1,len(recorrido_final)):
        visitado = recorrido_final[i]
        peso = grafo.peso_arista(padre[visitado] , visitado)
        costo = costo + peso[pos_modo]

    return recorrido_final , costo

def centralidad(grafo, cantidad, pos_modo):

    cent = betweeness_centrality(grafo, pos_modo)
    return (top_k(cent, cantidad))
