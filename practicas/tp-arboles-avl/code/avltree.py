from binarytree import searchR, smallerOf

class AVLTree:
	root = None

class AVLNode:    
    parent = None
    leftnode = None
    rightnode = None
    key = None
    value = None
    bf = 0
    h = 0

def print_tree(node, level=0):
    if node is not None:
        print_tree(node.rightnode, level + 1)
        print('    ' * level + f"{node.value}")
        print_tree(node.leftnode, level + 1)


def update_altura_y_bf(node):
    if node is None:
        return
    left_h = node.leftnode.h if node.leftnode else -1
    right_h = node.rightnode.h if node.rightnode else -1
    node.h = 1 + max(left_h, right_h)
    node.bf = left_h - right_h


def rotateLeft(tree, avlNode):
    new_root = avlNode.rightnode
    avlNode.rightnode = new_root.leftnode
    
    if new_root.leftnode is not None:
        new_root.leftnode.parent = avlNode
    new_root.parent = avlNode.parent
    
    if avlNode.parent is None:
        tree.root = new_root
    else:
        if avlNode.parent.leftnode == avlNode:
            avlNode.parent.leftnode = new_root
        else:
            avlNode.parent.rightnode = new_root
    
    new_root.leftnode = avlNode
    avlNode.parent = new_root

    update_altura_y_bf(avlNode)
    update_altura_y_bf(new_root)
    return new_root


def rotateRight(tree, avlNode):
    new_root = avlNode.leftnode
    avlNode.leftnode = new_root.rightnode
    
    if new_root.rightnode is not None:
        new_root.rightnode.parent = avlNode
    
    new_root.parent = avlNode.parent
    
    if avlNode.parent is None:
        tree.root = new_root
    else:
        if avlNode.parent.rightnode == avlNode:
            avlNode.parent.rightnode = new_root
        else:
            avlNode.parent.leftnode = new_root
    
    new_root.rightnode = avlNode
    avlNode.parent = new_root

    update_altura_y_bf(avlNode)
    update_altura_y_bf(new_root)
    return new_root


def rebalance(tree, node):
    update_altura_y_bf(node)

    if node.bf < -1:
        if node.rightnode and node.rightnode.bf > 0:
            rotateRight(tree, node.rightnode)
            rotateLeft(tree, node)
        else:
            rotateLeft(tree, node)
    elif node.bf > 1:
        if node.leftnode and node.leftnode.bf < 0:
            rotateLeft(tree, node.leftnode)
            rotateRight(tree, node)
        else:
            rotateRight(tree, node)

    if node.parent:
        rebalance(tree, node.parent)
    else:
        update_altura_y_bf(tree.root)


def update_bf(tree, node):
    if node is None:
        return
    update_altura_y_bf(node)
    
    if node.bf < -1 or node.bf > 1:
        rebalance(tree, node)
    else:
        update_bf(tree, node.parent)
        

def insert(tree, value, key):
    new_node = AVLNode()
    new_node.value = value
    new_node.key = key

    if tree.root is None:
        tree.root = new_node
        return new_node

    current = tree.root
    parent = None
    while current:
        parent = current
        if key < current.key:
            current = current.leftnode
        else:
            current = current.rightnode

    new_node.parent = parent
    if key < parent.key:
        parent.leftnode = new_node
    else:
        parent.rightnode = new_node

    update_bf(tree, parent)
    return new_node


def delete_por_casos(tree, node):
    parent = node.parent

    # Caso 1: nodo hoja
    
    if node.leftnode is None and node.rightnode is None:
        if parent:
            if parent.leftnode == node:
                parent.leftnode = None
            else:
                parent.rightnode = None
        else:
            tree.root = None

    # Caso 2: nodo con 2 hijos
    elif node.leftnode and node.rightnode:
        
        successor = smallerOf(node.rightnode)
        node.key, node.value = successor.key, successor.value
        delete_por_casos(tree, successor)
        
        return  

    # Caso 3: nodo con 1 hijo
    else:
        child = node.leftnode if node.leftnode else node.rightnode
        if parent:
            if parent.leftnode == node:
                parent.leftnode = child
            else:
                parent.rightnode = child
            child.parent = parent
        else:
            tree.root = child
            child.parent = None
            
    update_bf(tree, tree.root)


def delete(tree, element):
    
    node = searchR(tree.root, element)
    
    if node is None:
        return None
    else:
        delete_por_casos(tree, node)