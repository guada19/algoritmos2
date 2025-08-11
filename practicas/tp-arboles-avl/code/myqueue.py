from linkedlist import *

def enqueue(L, element):
    
    new_node = Node()
    new_node.value = element
    
    if L.head is None:
        L.head = new_node
    else:
        current = L.head
        while current.nextNode is not None:
            current = current.nextNode
        current.nextNode = new_node
        

def dequeue(L):
    if L.head is None:
        return None
    else:
        current = L.head
        L.head = current.nextNode
        return current.value
