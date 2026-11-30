"""
This fortune balances timeless wisdom with a memorable cadence, offering generous counsel on stepping back from hyper-connected 2026 digital noise.
It gently reminds us that true identity and sanctuary still await in the quiet, unlit spaces beyond our screens.
"""

import os

LINE = 'Look past the glowing edge; the quiet room still holds your name.'

def main():
    newline = '\n'
    content = LINE + newline
    assert 1 <= len(content) <= 80, 'Content length out of bounds'
    assert '\n' not in LINE, 'Content must be a single line'
    
    output_dir = os.environ.get('MAKEFUN_OUTPUT_DIR', '/output')
    os.makedirs(output_dir, exist_ok=True)
    
    file_path = os.path.join(output_dir, 'entry.txt')
    with open(file_path, 'w', encoding='utf-8') as f:
        f.write(content)

if __name__ == '__main__':
    main()
