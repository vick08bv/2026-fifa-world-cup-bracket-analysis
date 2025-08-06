import json
import numpy as np
from pathlib import Path
import matplotlib.pyplot as plt
from matplotlib import colormaps, ticker
from src.plot_utils import heatmap, annotate_heatmap


def matrices_from_dicts(dictionaries, n):
    m1 = np.zeros(shape=(n, n), dtype=int)
    m2 = np.zeros(shape=(n, n), dtype=int)
    for k in dictionaries.keys():
        t1, t2 = k.split('-')
        ms = sorted(dictionaries[k].keys(), key=lambda t: dictionaries[k][t], reverse=True)[0]
        m1[int(t1[0]) - 1][int(t2[0]) - 1] = list(dictionaries[k].keys()).index(ms)
        m2[int(t1[0]) - 1][int(t2[0]) - 1] = dictionaries[k][ms]
    return m1, m2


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
positions = [['1A', '2A', '3A', '4A'], ['1B', '2B', '3B', '4B'], ['1D', '2D', '3D', '4D']]

for i in range(len(teams)):
    j = (i+1) % len(teams)
    file_name = teams[i][:3].lower() + '_' + teams[j][:3].lower()
    json_path = data_path / (file_name + '.json')
    img_path = data_path / (file_name + '_heatmap' + '.png')

    with open(json_path) as file:
        dics = json.load(file)

    data, values = matrices_from_dicts(dics, 4)
    data = len(plot_labels) - data - 1
    fmt = ticker.FuncFormatter(lambda x, y: plot_labels[x] + '\n' + str(y))

    f, ax = plt.subplots(figsize=(6, 6))
    im, _ = heatmap(data, positions[i], positions[j], ax=ax,
                    cmap=colormaps['gist_gray'].resampled(len(plot_labels)),
                    cbar=False, cbar_kw=dict(ticks=range(len(plot_labels)), format=fmt))

    annotate_heatmap(im, data, values, valfmt=fmt, size=8, fontweight='bold', threshold=2,
                     textcolors=('red', 'black'))

    ax.set_title(f'Most likely latest meeting stage for {teams[i]} and {teams[j]}')
    plt.tight_layout()
    plt.savefig(img_path, dpi=300)
