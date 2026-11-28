import json
import os

repo_root = os.path.dirname(os.path.abspath(__file__))
notebook_path = os.path.join(repo_root, 'movie_analysis_pipeline.ipynb')

with open(notebook_path, 'r') as f:
    nb = json.load(f)

code_cells = []
for cell in nb['cells']:
    if cell['cell_type'] == 'code':
        source = "".join(cell['source'])
        # Filter out jupyter magic commands
        source_lines = [line for line in source.split('\n') if not line.strip().startswith('!') and not line.strip().startswith('%')]
        code_cells.append("\n".join(source_lines))

full_script = "\n\n".join(code_cells)

with open(os.path.join(repo_root, 'notebook_export.py'), 'w') as f:
    f.write(full_script)

print("Created notebook_export.py")
