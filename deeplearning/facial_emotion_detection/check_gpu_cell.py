import json
with open('code/maburacz_Facial_Emotion_Detection.ipynb', 'r', encoding='utf-8') as f:
    nb = json.load(f)
for i, cell in enumerate(nb['cells']):
    if cell['cell_type'] == 'code':
        source = "".join(cell.get('source', []))
        if 'tensorflow' in source.lower() and '!pip' in source.lower():
            print(f"--- Cell {i} ---")
            print(source)
