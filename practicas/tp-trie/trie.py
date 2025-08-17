class Trie:
	root = None

class TrieNode:
    parent = None
    children = None   
    key = None
    isEndOfWord = False


def imprimir_trie(nodo, nivel=0):
    if nodo.key is not None: 
        marca = "*" if nodo.isEndOfWord else ""
        print(" " * (nivel * 2) + f"{nodo.key}{marca}")
        
    if nodo.children is not None:
        for hijo in nodo.children:
            imprimir_trie(hijo, nivel + 1)


def insertR(node, element):
    
    if len(element) <= 0:
        return 
    
    char = element[0]        
    hijo_in = None

    if node.children is not None:
        for children in node.children:
            if children.key == char:
                hijo_in = children
                break
    
    if hijo_in is None:
        if node.children is None:
            node.children = []
        
        new_node = TrieNode()
        new_node.parent = node
        new_node.key = char
        if len(element) == 1:
            new_node.isEndOfWord = True
        node.children.append(new_node)
        hijo_in= new_node
    
    insertR(hijo_in, element[1:])
        
def insert(T, element):
    
    if T is None or T.root is None:
        root = TrieNode()
        root.key = " "
        T.root = root
    
    insertR(T.root, element)

def searchR(node, element):
    
    if not element:
        return node.isEndOfWord
    
    char = element[0]
    nodo_hijo = None
    
    if node.children is not None:
        for child in node.children:
            if child.key == char:
                nodo_hijo = child
    
    if nodo_hijo is None:
        return False

    return searchR(nodo_hijo, element[1:])

def search(T, element):
    if T is None or T.root is None:
        return False
    return searchR(T.root, element)
   
'''
casos: 1- Elemento presente y único, se borran todos los nodos
        2- Parte de otro elemento más grande (se desmarca el final de palabra)
        3- Elemento presente y tiene al menos 1 elemento incluido se eliminan los nodos de la palabra 
        hasta la primer hoja del elem más largo  
'''
 
def deleteR(node, element):
    if node is None:
        return 
    



def delete(T, element):
    
    if T is None or T.root is None or not search(T, element):
        return T
    

    
    
    

r = Trie()

insert(r, "hola")
insert(r, "holanda")
insert(r, "hora")
insert(r, "ex")
print(search(r, "hol"))
imprimir_trie(r.root)