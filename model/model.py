import networkx as nx
from networkx import bfs_tree, dfs_tree

from database.dao import DAO
from model import tratta
from model.tratta import Tratte


class Model:
    def __init__(self):
        self.G = None
        self._lista_stazioni = None
        self._dizionario = {}
        self._dizionario_stazioni = {}

        self._soluzione_migliore = []

    def build_graph(self, year: int):
        """
        Costruisce il grafo (self.G) delle stazioni considerando solo le tratte
        con campo `anno` <= year passato come argomento.
        Quindi il grafo avrà solo i nodi che appartengono almeno ad una tratta, non tutti quelli disponibili.
        :param year: anno limite fino al quale selezionare le tratte da includere.
        """
        # TODO
        dao = DAO()
        if self._lista_stazioni is not None:
             pass
        else:
            self._lista_stazioni = dao._get_stazioni()
            for stazione in self._lista_stazioni:
                self._dizionario_stazioni[stazione.id] = stazione
        if self._dizionario != {}:
            pass
        else:
            self._dizionario = dao._get_tratte()


        # if self.G is not None:
        #     pass
        # else:
        #     self.G = nx.Graph()
        #     for stazione in self._lista_stazioni:
        #         self.G.add_node(stazione.id)


        self.G = nx.Graph()
        for tratta in self._dizionario:
            if self._dizionario[tratta].anno <= year:

                u = self._dizionario[tratta].id_stazione1
                v = self._dizionario[tratta].id_stazione2
                self.G.add_node(self._dizionario_stazioni[u])
                self.G.add_node(self._dizionario_stazioni[v])
                self.G.add_edge(self._dizionario_stazioni[u], self._dizionario_stazioni[v])

        return self.G
    def get_nodes(self):
        """
        Restituisce la lista delle stazioni presenti nel grafo.
        :return: lista delle stazioni presenti nel grafo.
        """
        # TODO
        lista_stazioni = []
        for oggetto in self._lista_stazioni:
            if oggetto in self.G:
                lista_stazioni.append(oggetto)
        return lista_stazioni

    def get_num_neighbors(self, node):
        """
        Restituisce il grado (numero di vicini diretti) del nodo stazione.
        :param node: una stazione (cioè un nodo del grafo)
        :return: numero di vicini diretti del nodo indicato
        """
        # TODO
        return self.G.degree(node)

    def get_num_connected_components(self):
        """
        Restituisce il numero di componenti connesse del grafo.
        :return: numero di componenti connesse
        """
        # TODO
        return nx.number_connected_components(self.G)

    def get_reachable(self, start):
        """
        Deve eseguire almeno 2 delle 3 tecniche indicate nella traccia:
        * Metodi NetworkX: `dfs_tree()`, `bfs_tree()`
        * Algoritmo ricorsivo DFS
        * Algoritmo iterativo
        per ottenere l'elenco di stazioni raggiungibili da `start` e deve restituire uno degli elenchi calcolati.
        :param start: nodo di partenza, da non considerare nell'elenco da restituire.

        ESEMPIO
        a = self.get_reachable_bfs_tree(start)
        b = self.get_reachable_iterative(start)
        b = self.get_reachable_recursive(start)

        return a
        """

        # TODO
        lista_tratte = []
        for tratta in self._dizionario.values():
            if self.G.has_edge(self._dizionario_stazioni[tratta.id_stazione1], self._dizionario_stazioni[tratta.id_stazione2]):
                lista_tratte.append(tratta)


        self._ricorsione(start.id,self._soluzione_migliore,lista_tratte)
        # albero = bfs_tree(self.G,start)
        # for i in albero:
        #     self._soluzione_migliore.append(i)

        return self._soluzione_migliore



    def _ricorsione(self, attuale, soluzione_parziale, lista_tratte):
        if len(soluzione_parziale) > len(self._soluzione_migliore):
            self._soluzione_migliore = soluzione_parziale

        for tratte in lista_tratte:

            if tratte.id_stazione1 == attuale:
                soluzione_parziale.append(self._dizionario_stazioni[tratte.id_stazione2])
                self._ricorsione(tratte.id_stazione2,soluzione_parziale,lista_tratte)

