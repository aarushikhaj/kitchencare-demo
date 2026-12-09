import base64, pathlib
d = pathlib.Path(__file__).parent
s = (d / 'src.html').read_text()
b = base64.b64encode((d / 'logo.png').read_bytes()).decode()
page = s.replace('__LOGO__', 'data:image/png;base64,' + b)
(d / 'index.html').write_text(page)
# Standalone copy for hosting outside claude.ai (GitHub Pages): needs its own doctype and viewport tag.
head = ('<!doctype html>\n<html lang="en">\n<head>\n<meta charset="utf-8">\n'
        '<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">\n'
        '<style>html,body{margin:0}img{max-width:100%}[hidden]{display:none!important}</style>\n')
(d / 'site').mkdir(exist_ok=True)
(d / 'site' / 'index.html').write_text(head + page + '\n</html>\n')
print('built')
