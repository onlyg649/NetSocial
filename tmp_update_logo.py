from pathlib import Path

for path in sorted(Path('.').glob('*.html')):
    text = path.read_text()
    if '<div class="site-logo">' in text:
        new_text = text.replace('        <div class="site-logo">', '        <a href="index.html" class="site-logo">', 1)
        new_text = new_text.replace('\n        </div>\n\n                <!-- Navigation menu for moving across topic pages -->', '\n        </a>\n\n                <!-- Navigation menu for moving across topic pages -->', 1)
        if new_text != text:
            path.write_text(new_text)
            print('Updated', path.name)
