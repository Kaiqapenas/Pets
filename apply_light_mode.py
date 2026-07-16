import os

filepath = r'c:\Users\ianbe\Documents\GitHub\Pets\pets\templates\pets\galeria.html'
with open(filepath, 'r', encoding='utf-8') as f:
    lines = f.readlines()

new_lines = []
for i, line in enumerate(lines):
    l = line
    if '/* Dark Mode Digitown (padrão) */' in l:
        l = l.replace('/* Dark Mode Digitown (padrão) */', '/* Light Mode Digitown (padrão) */')
    elif '--color-bg-primary: var(--color-black-900);' in l:
        l = '      --color-bg-primary: var(--color-white-50);\n'
    elif '--color-bg-card: rgba(255, 250, 250, 0.05);' in l:
        l = '      --color-bg-card: var(--color-gray-100);\n'
    elif '--color-text-primary: var(--color-white-50);' in l:
        l = '      --color-text-primary: var(--color-black-900);\n'
    elif '--color-border-primary: rgba(255, 250, 250, 0.18);' in l:
        l = '      --color-border-primary: var(--color-black-900);\n'
    elif '--color-surface: rgba(255, 250, 250, 0.08);' in l:
        l = '      --color-surface: var(--color-white-50);\n'
    elif '--color-gray-100: rgba(255, 250, 250, 0.12);' in l:
        l = '      --color-gray-100: #EEEEEF;\n'
    elif 'background-color: var(--color-black-900);' in l:
        l = l.replace('background-color: var(--color-black-900);', 'background-color: var(--color-bg-primary);')
    elif 'background: var(--color-black-900);' in l:
        l = l.replace('background: var(--color-black-900);', 'background: var(--color-bg-primary);')
    elif 'color: var(--color-white-50);' in l:
        # Keep white text for primary blue buttons / success notifications
        if i+1 not in [264, 271, 405, 418, 592, 598] and 'background: var(--color-blue-500);' not in l and 'background: #3a1f1f;' not in l:
            l = l.replace('color: var(--color-white-50);', 'color: var(--color-text-primary);')
    elif 'color: rgba(255, 250, 250, 0.72);' in l:
        l = l.replace('rgba(255, 250, 250, 0.72)', 'rgba(31, 30, 28, 0.72)')
    elif 'color: rgba(255, 250, 250, 0.65);' in l:
        l = l.replace('rgba(255, 250, 250, 0.65)', 'rgba(31, 30, 28, 0.65)')
    elif 'color: rgba(255, 250, 250, 0.7);' in l:
        l = l.replace('rgba(255, 250, 250, 0.7)', 'rgba(31, 30, 28, 0.7)')
    elif 'rgba(255, 250, 250,' in l:
        l = l.replace('rgba(255, 250, 250, ', 'rgba(31, 30, 28, ')
    elif 'rgba(255,250,250,' in l:
        l = l.replace('rgba(255,250,250,', 'rgba(31,30,28,')
        
    new_lines.append(l)

with open(filepath, 'w', encoding='utf-8') as f:
    f.writelines(new_lines)

print('Replaced successfully')
