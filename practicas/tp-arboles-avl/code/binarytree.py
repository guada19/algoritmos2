from linkedlist import *
from myqueue import *

class BinaryTree:
    root=None

class BinaryTreeNode:
    key=None
    value=None
    leftnode=None
    rightnode=None
    parent=None
    
def has_right(node):
    if node.rightnode is None:
        return False
    return True

def has_left(node):
    if node.leftnode is None:
        return False
    return True

def print_tree(node, level=0):
    if node is not None:
        print_tree(node.rightnode, level + 1)
        print('    ' * level + f"{node.value}")
        print_tree(node.leftnode, level + 1)
        
def print_tree_bf(node, level=0):
    if node is not None:
        print_tree(node.rightnode, level + 1)
        print('    ' * level + f"{node.bf}")
        print_tree(node.leftnode, level + 1)        
        

def print_tree_h(node, level=0):
    if node is not None:
        print_tree(node.rightnode, level + 1)
        print('    ' * level + f"{node.h}")
        print_tree(node.leftnode, level + 1)
        
        
#---------------------------- SEARCH ----------------------------------------------------------
def searchR(node, elem):
    if node is None:
        return None
    elif node.value == elem:
        return node
    else:
        if has_left(node):
            left = searchR(node.leftnode, elem)
            if left:
                return left
        if has_right(node):
            right = searchR(node.rightnode, elem)
            if right:
                return right

def search(B,element):
    if B.root is None:
        return None
    else:
        node = searchR(B.root, element)
        if node is None:
            return None
        else:
            return node.key
#---------------------------- INSERT ----------------------------------------------------------

def insertR(new_node, current_node):
    if new_node.key > current_node.key:
        if not has_right(current_node):
            current_node.rightnode = new_node
            new_node.parent = current_node
        else:
            insertR(new_node, current_node.rightnode)
    else:
        if not has_left(current_node):
            current_node.leftnode = new_node
            new_node.parent = current_node
        else:
            insertR(new_node, current_node.leftnode)
            
def insert(B, element, key):
    new_node = BinaryTreeNode()
    new_node.key = key
    new_node.value = element
    
    if B.root is None:
        B.root = new_node
        return key
    else:
        insertR(new_node, B.root)
        
#--------------------------- ENCONTRATR EL MENOR DE SUS MAYORES ------------------------------------
def smallerOf(node):
    while node.leftnode:
        node = node.leftnode
    return node

#--------------------------- DELETE ELEMENT  ------------------------------------------------------- 
 
def delete_aux(node):
    parent = node.parent 
    if node.leftnode is None and node.rightnode is None:
        if parent is not None:
            if parent.leftnode == node:
                parent.leftnode = None
            else:
                parent.rightnode = None
        return node.key
    
    elif has_left(node) and has_right(node):
        nodo_a_cambiar = smallerOf(node.rightnode)
        key = node.key
        node.key = nodo_a_cambiar.key
        if parent.rightnode == node:
            parent.rightnode = nodo_a_cambiar
        else:
            parent.leftnode = nodo_a_cambiar
        parent_nodo = nodo_a_cambiar.parent
        if parent_nodo.leftnode == nodo_a_cambiar:
            parent_nodo.leftnode = None
        elif parent_nodo.rightnode == nodo_a_cambiar:
            parent_nodo.rightnode = None
        nodo_a_cambiar.rightnode = node.rightnode
        nodo_a_cambiar.leftnode = node.leftnode
        return key
    
    else:
        if parent != None and has_left(node):
            if parent.rightnode == node:
                parent.rightnode = node.leftnode
                node.parent == None
            else:
                parent.leftnode = node.leftnode
                node.parent == None
        elif parent != None:
            if parent.rightnode == node:
                parent.rightnode = node.rightnode
                node.parent == None
            else:
                parent.leftnode = node.rightnode
                node.parent == None
        return node.key

def delete_help(B, node):
  
  if has_left(node) and has_right(node):
    nodo_a_cambiar = smallerOf(node.rightnode)
    key = node.key
    node.key = nodo_a_cambiar.key
    parent_nodo = nodo_a_cambiar.parent
    if parent_nodo.leftnode == nodo_a_cambiar:
        parent_nodo.leftnode = None
    elif parent_nodo.rightnode == nodo_a_cambiar:
        parent_nodo.rightnode = None
    nodo_a_cambiar.rightnode = node.rightnode
    nodo_a_cambiar.leftnode = node.leftnode
    B.root = nodo_a_cambiar
    return key

def delete(B, element):
    if B.root is None:
        return None
    else:
        node = searchR(B.root, element)
        if node == None:
            return 
        elif node == B.root:
            return delete_help(B, node)
        else:
            return delete_aux(node)

#---------------------------- DELETE KEY ----------------------------------------------------------
def deleteKey(B, key):
    if B.root is None:
        return None
    node = searchR(B.root, access(B, key))
    if node == None:
        return
    elif node == B.root:
        return delete_help(B, node)
    else:
        return delete_aux(node)

#----------------------------------- ACCESS --------------------------------------------------------
def accessR(node, key):
    if node.key == key:
        return node
    elif node.key > key:
        if has_left(node):
            return accessR(node.leftnode, key)
    else:
        if has_right(node):
            return accessR(node.rightnode, key)

def access(B,key):
    if B.root is None:
        return None
    else:
        node = accessR(B.root, key)
        if node is not None:
            return node.value
        return None
    
#----------------------------------- UPDATE --------------------------------------------------------

def update(L,element,key):
    node = accessR(L.root, key)
    if node is not None:
        node.value = element
        return key
    else:
        return None
        
#----------------------------------- RECORRIDOS ----------------------------------------------------
#      ----------------------------------EN AMPLITUD ------------------------------------

def traverseBreadFirst(B):
    if B.root is None:
        return None
    else:
        recorrido = LinkedList()
        cola_recorridos = LinkedList()
        enqueue(cola_recorridos, B.root)
        while cola_recorridos.head is not None:
            current = dequeue(cola_recorridos)
            enqueue(recorrido, current.value)
            if has_left(current):
                enqueue(cola_recorridos, current.leftnode)
            if has_right(current):
                enqueue(cola_recorridos, current.rightnode) 
        return recorrido              

#      ---------------------------------- IN ORDER -------------------------------------

def in_orderR(L, node):
    if node is None:
        return None
    if has_left(node):
        in_orderR(L, node.leftnode)
    enqueue(L, node.value)
    if has_right(node):
        in_orderR(L, node.rightnode)
    return L

def traverseInOrder(B):
    if B.root is None:
        return None
    else:
        recorrido = LinkedList()
        return in_orderR(recorrido, B.root)

#      ---------------------------------- POST ORDER -----------------------------------     
def post_orderR(L, node):
    if node is None:
        return None
    if has_left(node):
        post_orderR(L, node.leftnode)
    if has_right(node):
        post_orderR(L, node.rightnode)
    enqueue(L, node.value)
    return L

def traverseInPostOrder(B):
    if B.root is None:
        return None
    else:
        recorrido = LinkedList()
        return post_orderR(recorrido, B.root)

#      ---------------------------------- PRE ORDER -----------------------------------    
def pre_orderR(L, node):
    if node is None:
        return None
    enqueue(L, node.value)
    if has_left(node):
        pre_orderR(L, node.leftnode)
    if has_right(node):
        pre_orderR(L, node.rightnode)
    return L

def traverseInPreOrder(B):
    if B.root is None:
        return None
    else:
        recorrido = LinkedList()
        return pre_orderR(recorrido, B.root)

