from typing import Iterable, Callable
from src.tree_utils import build_tree, update_tree_data, is_eliminated


def basic_choice(tuples: Iterable, *args: str) -> tuple:
    """Select the first (local) team from each match to advance"""
    return tuple(t[0] for t in tuples)


def hosts_choice(tuples: Iterable, *args: str) -> tuple:
    """
    Select the most preferred teams from each match to advance.
    :param tuples: pairs of teams in each match
    :param args: teams preferred to advance, in descending priority
    :return: tuple of selected winners, if no preferred team is present in a match, select the first team
    """
    winners = []
    for t in tuples:
        b = True
        for a in args:
            if a in t:
                winners.append(a)
                b = False
                break
        if b:
            winners.append(t[0])
    return tuple(winners)


def update_bracket(initial_bracket: dict, actual_bracket: dict, group_winners: str, combination: str) -> None:
    """
    Update the bracket with actual third-place team combinations.
    :param initial_bracket: full bracket including all possible matchups
    :param actual_bracket: bracket to be updated based on a specific combination
    :param group_winners: group winners waiting to face third-place teams
    :param combination: one specific combination of third-place teams
    """
    for k, t in initial_bracket.items():
        # select the corresponding matches for the actual combination
        if isinstance(t[1], tuple):
            g1 = t[0][1]
            g2 = combination[group_winners.index(g1)]
            actual_bracket[k] = (t[0][0] + g1, t[1][0][0] + g2)


def simulate_scenario(initial_bracket: dict, actual_bracket: dict, group_winners: str,
                      combination: str, choice_function: Callable, *args: str) -> tuple[list, str]:
    """
    Simulate one possible bracket scenario and evaluate team outcomes.
    :param initial_bracket: full bracket including all possible matchups
    :param actual_bracket: bracket to be updated based on a specific combination
    :param group_winners: group winners waiting to face third-place teams
    :param combination: one specific combination of third-place teams
    :param choice_function: function used to determine the winner
    :param args: teams to be analyzed in the simulation
    :return: a list indicating whether each of analyzed teams reached the knockout stage,
    then the latest match between any two analyzed teams in args or None if they never met
    """
    # update data into the bracket
    update_bracket(initial_bracket, actual_bracket, group_winners, combination)
    tree = build_tree(actual_bracket, "0")
    update_tree_data(tree, choice_function, *args)
    are_qualified = [not is_eliminated(tree, team) for team in args]
    # search for the latest stage match between teams in args
    if sum(are_qualified) > 1:
        matches = list(tree.filter_nodes(lambda node: all((n in args for n in node.data))))
        return are_qualified, sorted(matches, key=lambda n: int(n.tag.split('_')[0]))[0].tag
    else:
        return are_qualified, None
