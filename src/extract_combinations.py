from pathlib import Path

root_path = Path(__file__).resolve().parents[1]
table_path = root_path / 'data' / 'wikipedia_table.txt'
combinations_path = root_path / 'data' / 'combinations.txt'

clean_lines = []
with open(table_path, 'r') as file:
    lines = file.readlines()
    i = 0
    for line in lines:
        i += 1
        if i % 3 == 0:
            line = line.strip().replace('|', '').replace('\'', '').replace(' ', '').replace('3', '')
            clean_lines.append(line[8:16] + '\n')

with open(combinations_path, 'w') as file:
    for line in clean_lines:
        file.write(line)
