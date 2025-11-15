from nbformat import read, write
from nbclient import NotebookClient
import sys

nb_path = r"c:\Users\LEGION\OneDrive\Desktop\New folder py (2)\profit_analysis.ipynb"
out_path = r"c:\Users\LEGION\OneDrive\Desktop\New folder py (2)\profit_analysis_executed.ipynb"

with open(nb_path, 'r', encoding='utf-8') as f:
    nb = read(f, as_version=4)

client = NotebookClient(nb, timeout=600, kernel_name='python3')
client.execute()

with open(out_path, 'w', encoding='utf-8') as f:
    write(nb, f)

print('Executed notebook and wrote to', out_path)
