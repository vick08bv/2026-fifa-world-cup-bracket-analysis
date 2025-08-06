import json
from pathlib import Path
import matplotlib.pyplot as plt
from matplotlib import cm


def sum_of_dicts(dictionaries, keys):
    return {k: sum((dictionaries[c][k] for c in dictionaries)) for k in keys}


# Scenarios for a group of teams
teams = 2
labels = ['1_final', '2_final', '4_final', '8_final', '16_final']
for i in range(1, teams + 1):
    labels.append('team_' + str(i) + '_qualified')
labels.append('all_eliminated')

plot_labels = ['Grand Final', 'Semifinals', 'Quarterfinals', 'Round of 16', 'Round of 32',
               'Second Team KO', 'First Team KO', 'Both KO']
plot_labels.reverse()

data_path = Path(__file__).resolve().parents[1] / 'plots'
teams = ['Mexico', 'Canada', 'USA Team']

for i in range(len(teams)):
    j = (i+1) % len(teams)
    file_name = teams[i][:3].lower() + '_' + teams[j][:3].lower()
    json_path = data_path / (file_name + '.json')
    img_path = data_path / data_path / (file_name + '_summary' + '.png')

    with open(json_path) as file:
        dics = json.load(file)

    summary = sum_of_dicts(dics, labels)

    f, ax = plt.subplots(figsize=(10, 6))
    values = list(reversed(summary.values()))
    cmap = cm.get_cmap('gist_gray', len(plot_labels) + 6)
    colors = [cmap(i) for i in range(3, len(plot_labels) + 3)]
    lb = ax.bar(plot_labels, values, color=colors)
    ax.bar_label(lb, label_type='center', fontsize='12')
    ax.legend()
    ax.set_title(f'Number of cases by stage as latest stage for {teams[i]} and {teams[j]}')
    plt.tight_layout()
    plt.savefig(img_path, dpi=300)
