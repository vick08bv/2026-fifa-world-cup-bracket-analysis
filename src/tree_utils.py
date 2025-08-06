from typing import Callable
from treelib import Tree, Node


def generate_tag(parent_tag: str) -> str:
    """
    Create the tag for a node.
    :param parent_tag: parent node's tag
    :return: tag of the previous stage match
    """
    sp = parent_tag.split('_')
    n = str(int(sp[0]) * 2)
    return n + '_' + sp[1]


def add_children(parent: Node, tree: Tree, bracket: dict) -> None:
    """
    Add the two preceding matches as children of the current node.
    :param parent: parent node representing the current match
    :param tree: node's tree
    :param bracket: dictionary with match data
    """
    children = bracket.get(parent.identifier, tuple())
    if len(children) == 0:
        return
    if isinstance(children[0], int):
        tag = generate_tag(parent.tag)
        for n in children:
            node = Node(tag, n)
            tree.add_node(node, parent=parent.identifier)
            add_children(node, tree, bracket)
    else:
        parent.data = children


def build_tree(bracket: dict, identifier: str) -> Tree:
    """
    Construct a tree representing the bracket, rooted at the final match.
    :param bracket: dictionary with match data
    :param identifier: an arbitrary id for the tree
    :return: the constructed bracket tree
    """
    n = max(bracket.keys())
    tree = Tree(identifier=identifier)
    root = Node('1_final', n)
    tree.add_node(root)
    add_children(root, tree, bracket)
    return tree


def update_node_data(node: Node, tree: Tree, choice_function: Callable, *args) -> None:
    """
    Simulate a match of the tournament
    :param node: node representing the current match
    :param tree: bracket tree
    :param choice_function: function used to determine the winner
    :param args: favorite teams, passed to the choice_function
    """
    if not node.is_leaf(tree.identifier):
        children = tree.children(node.identifier)
        for c in children:
            update_node_data(c, tree, choice_function, *args)
        node.data = choice_function((c.data for c in children), *args)


def update_tree_data(tree: Tree, choice_function: Callable, *args) -> None:
    """
    Simulate every match of a tournament
    :param tree: tree representing the bracket
    :param choice_function: function used to determine the winner
    :param args: favorite teams, passed to the choice_function
    """
    update_node_data(tree[tree.root], tree, choice_function, *args)


def is_eliminated(tree: Tree, team: str) -> bool:
    """ Determine whether a team was eliminated in the group stage."""
    for l in tree.leaves():
        if team in l.data:
            return False
    return True
