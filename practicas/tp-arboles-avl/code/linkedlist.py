
class LinkedList:
    head = None
    
class Node:
    value = None
    nextNode = None

def mostrar_lista(L):
    
    if L.head is None:
        return print("[]")
    else:
        nodo_actual = L.head
        print("[", end = "")
        while nodo_actual is not None:
            print(f" {nodo_actual.value},", end = "")
            nodo_actual = nodo_actual.nextNode
        print("]")

def mostrar_lista_de_listas(lista):
    actual = lista.head
    while actual is not None:
        sublista = actual.value  
        mostrar_lista(sublista)
        actual = actual.nextNode
        
def add(L, element):
    nodo_nuevo = Node()
    nodo_nuevo.value = element
    if L.head == None:
        L.head = nodo_nuevo
    else:
        nodo_nuevo.nextNode = L.head
        L.head = nodo_nuevo
    
    return L

def searchL(L, element):
    if L.head is None:
        return None
    else:
        node = L.head
        pos = 0
        while node is not None:
            if node.value == element:
                return pos
            pos +=1
            node = node.nextNode
        return None

def length(L):
    
    if L.head is None:
        return 0
    else:
        node = L.head
        cant_elem = 0
        while node is not None:
            cant_elem +=1
            node = node.nextNode
        return cant_elem

def insertL(L, elem, pos):
    if pos < 0 or pos > length(L):
        return None
    elif pos == 0:
        add(L, elem)
        return pos
    else:
        nodo_nuevo = Node()
        nodo_nuevo.value = elem
        nodo_actual = L.head
        
        for i in range(pos-1):
            nodo_actual = nodo_actual.nextNode
        
        aux = nodo_actual.nextNode
        nodo_actual.nextNode = nodo_nuevo
        nodo_nuevo.nextNode = aux
        return pos

def deleteL(L, elem):
    if L.head is None:
        return None
    else:
        pos = searchL(L, elem)
        if pos == None:
            return None
        elif pos == 0:
            nodo = L.head
            L.head = nodo.nextNode
        else:
            nodo = L.head
            for i in range(pos-1):
                nodo = nodo.nextNode
            aux = nodo.nextNode.nextNode
            nodo.nextNode = aux

def access(L, pos):
    if pos < 0 or pos >= length(L):
        return None
    else:
        node = L.head
        for i in range(pos):
            node = node.nextNode
        return node.value

def updateL(L, elem, pos):
    if pos < 0 or pos >= length(L):
        return None
    else:
        node = L.head
        for i in range(pos):
            node = node.nextNode
        
        node.value = elem
        #return pos

def reverse(L):
    if L.head is None:
        return None
    elif length(L) == 1:
        return L
    else:
        prev = L.head
        node = prev.nextNode
        prev.nextNode = None
        
        while node.nextNode is not None:
            aux = node.nextNode
            node.nextNode = prev
            prev = node
            node = aux 

        node.nextNode = prev
        L.head = node
    
    return L

