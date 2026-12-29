# one-line monday alarm excuse
from pathlib import Path; TEXT = 'Monday ate my alarm, hid my keys in the fridge, and left me negotiating with a coffee machine that had also called in sick.'; Path('/output').mkdir(parents=True, exist_ok=True); Path('/output/entry.txt').write_text(TEXT, encoding='utf-8'); print(TEXT)
