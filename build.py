import pathlib
t = pathlib.Path('template.html').read_text()
blocks = []
for i in range(1, 11):
    py = pathlib.Path(f'py/lab{i}.py').read_text().rstrip()
    out = pathlib.Path(f'out/lab{i}.txt').read_text().rstrip()
    assert '</script' not in py and '</script' not in out
    blocks.append(f'<script type="text/plain" id="py{i}">{py}</script>')
    blocks.append(f'<script type="text/plain" id="out{i}">{out}</script>')
    pyr = pathlib.Path(f'py_ru/lab{i}.py').read_text().rstrip(); outr = pathlib.Path(f'out_ru/lab{i}.txt').read_text().rstrip()
    blocks.append(f'<script type="text/plain" id="pyru{i}">{pyr}</script>')
    blocks.append(f'<script type="text/plain" id="outru{i}">{outr}</script>')
t = t.replace('/*LABS_RU*/', pathlib.Path('labs_ru.js').read_text())
t = t.replace('/*EXTRAS*/', pathlib.Path('extras.js').read_text())
pathlib.Path('index.html').write_text(t.replace('<!--PYCODE-->', '\n'.join(blocks)))
print('ok', len(t))
