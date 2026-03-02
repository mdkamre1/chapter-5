class Node():
    def __init__(self, data, parent_node=None, left_child=None, right_child=None):
        self.data = data
        self._parent = parent_node
        self._left_child = left_child
        self._right_child = right_child

    def __repr__(self):
        left = self._left_child if self._left_child is not None else ''
        right = self._right_child if self._right_child is not None else ''
        return f'{self.data}<{left}><{right}>#'

class Tree():
    def __init__(self):
        self._root_node = None

    def __repr__(self):
        return f'<Tree: {self._root_node}>'

    def insert(self, data):
        """
        Inserts a new value in the BST
        """
        current_node = self._root_node
        parent_node = None
        while current_node:
            parent_node = current_node
            if data <= current_node.data:
                current_node = current_node._left_child
            else:
                current_node = current_node._right_child

        new_node = Node(data, parent_node=parent_node)
        if parent_node is None:
            if self._root_node is None:
                self._root_node = new_node
            else:
                raise(ValueError)
        elif new_node.data < parent_node.data:
            parent_node._left_child = new_node
        else:
            parent_node._right_child = new_node

    def _find(self, data):
        """
        Find the node containing the data.
        """
        current = self._root_node
        while current:
            if current.data == data:
                return current
            elif current.data > data:
                current = current._left_child
            else:
                current = current._right_child
        return None        

    def _detach_node(self, node):
        """
        Detach a node from the tree. Node to be detached has one child at most.
        An error will be raised otherwise.
        """
        # 1. Check if the node has two children (Not allowed for simple detach)
        if node._left_child is not None and node._right_child is not None:
            raise ValueError("Cannot detach a node with two children.")

        # 2. Identify the single child (could be None if it's a leaf)
        child = node._left_child if node._left_child else node._right_child

        # 3. Handle detaching the Root Node
        if node == self._root_node:
            self._root_node = child
            if child:
                child._parent = None
        
        # 4. Handle detaching a non-root node
        else:
            parent = node._parent
            # Connect the parent to the node's child (the "bypass")
            if parent._left_child == node:
                parent._left_child = child
            else:
                parent._right_child = child
            
            # If the node had a child, update that child's parent pointer
            if child:
                child._parent = parent

        # 5. Clean up the detached node for safety
        node._parent = None
        node._left_child = None
        node._right_child = None