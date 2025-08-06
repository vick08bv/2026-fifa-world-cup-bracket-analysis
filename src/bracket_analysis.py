import copy
import json
from pathlib import Path
from constants import WINNERS_2026, BRACKET_2026
from src.bracket_simulation import hosts_choice, simulate_scenario


def summarize(*args):
    """
    Summarizes how the given teams are paired in the 495 possible scenarios.
    :param args: Teams, represented by its respective group positions, to be analyzed
    :return: A dictionary resuming how the teams are matched or eliminated
    """
    summary = {l: 0 for l in labels}
    for combination in combinations:
        are_qualified, match_tag = simulate_scenario(BRACKET_2026, bracket, WINNERS_2026, combination, hosts_choice, *args)
        if not any(are_qualified):
            summary['all_eliminated'] += 1
        else:
            if sum(are_qualified) == 1:
                i = are_qualified.index(True)
                summary[('team_' + str(i + 1) + '_qualified')] += 1
            else:
                summary[match_tag] += 1
    return summary


root_path = Path(__file__).resolve().parents[1]
combinations_path = root_path / 'data' / 'combinations.txt'
with open(combinations_path, 'r') as file:
    combinations = [line.strip() for line in file.readlines()]

# Scenarios for a group of teams
teams = 2
labels = ['1_final', '2_final', '4_final', '8_final', '16_final']
for i in range(1, teams + 1):
    labels.append('team_' + str(i) + '_qualified')
labels.append('all_eliminated')

# analysis with two teams
bracket = copy.deepcopy(BRACKET_2026)
positions = [1, 2, 3, 4]

# Mexico vs Canada
summaries = {}
group_positions = []
for p in positions:
    for q in positions:
        group_positions.append([str(p) + 'A', str(q) + 'B'])

for result in group_positions:
    summaries['-'.join(result)] = summarize(*result)

with open(root_path / 'data' / 'mex_can.json', 'w') as f:
    json.dump(summaries, f, indent=2)

# Canada vs USA Team
summaries = {}
group_positions = []
for p in positions:
    for q in positions:
        group_positions.append([str(p) + 'B', str(q) + 'D'])

for result in group_positions:
    summaries['-'.join(result)] = summarize(*result)

with open(root_path / 'data' / 'can_usa.json', 'w') as f:
    json.dump(summaries, f, indent=2)

# USA Team vs Mexico
summaries = {}
group_positions = []
for p in positions:
    for q in positions:
        group_positions.append([str(p) + 'D', str(q) + 'A'])

for result in group_positions:
    summaries['-'.join(result)] = summarize(*result)

with open(root_path / 'data' / 'usa_mex.json', 'w') as f:
    json.dump(summaries, f, indent=2)

# analysis with three teams
labels = labels[0: -1] + ['team_' + str(3) + '_qualified'] + ['all_eliminated']
summaries = {}
group_positions = []
for p in positions:
    for q in positions:
        for r in positions:
            group_positions.append([str(p) + 'A', str(q) + 'B', str(r) + 'D'])

for result in group_positions:
    summaries['-'.join(result)] = summarize(*result)

with open(root_path / 'data' / 'all_hosts.json', 'w') as f:
    json.dump(summaries, f, indent=2)
