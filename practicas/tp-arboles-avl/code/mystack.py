from linkedlist import *

def push(L, element):
   add(L, element)
   return

def pop(L):
    if L.head is None:
        return None
    else:
        element = L.head
        L.head = L.head.nextNode
        return element.value
    
    
