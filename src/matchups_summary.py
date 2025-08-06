import csv
from pathlib import Path
from constants import GROUPS_2026, WINNERS_2026

root_path = Path(__file__).resolve().parents[1]
combinations_path = root_path / 'data' / 'combinations.txt'
with open(combinations_path, 'r') as file:
    combinations = [line.strip() for line in file.readlines()]

# Matrix of pairings, winners in rows, third_placed teams in columns
n, m = len(GROUPS_2026), len(WINNERS_2026)
matrix = [[0] * n for i in range(m)]
for c in combinations:
    for i in range(m):
        matrix[i][GROUPS_2026.index(c[i])] += 1

matrix_path = root_path / 'data' / 'matchups_matrix.csv'
with open(matrix_path, 'w', newline='') as file:
    csv.writer(file).writerows(matrix)
