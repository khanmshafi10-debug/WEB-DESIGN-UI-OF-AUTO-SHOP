import os
import re

base_path = r"c:\Users\AR LAPTOP\Downloads\ahmad faraz auto"
html_path = os.path.join(base_path, "index.html")
js_path = os.path.join(base_path, "assets", "index-D_qQMMfq.js")
css_path = os.path.join(base_path, "assets", "index-L_HFEDz9.css")

with open(html_path, 'r', encoding='utf-8') as f:
    html = f.read()

# Load JS
with open(js_path, 'r', encoding='utf-8') as f:
    js = f.read()
js = js.replace('"/assets/','"./assets/')
js = js.replace("'/assets/","'./assets/")

# Load CSS
with open(css_path, 'r', encoding='utf-8') as f:
    css = f.read()
css = css.replace('"/assets/','"./assets/')
css = css.replace("'/assets/","'./assets/")

# Replace <link> with <style>
css_tag = '<style>\n' + css + '\n</style>'
html = re.sub(r'<link rel="stylesheet".*?href="\./assets/index-L_HFEDz9.css">', css_tag, html)

# Replace <script src="..."> with <script type="module"> inline
script_tag = '<script type="module">\n' + js + '\n</script>'
html = html.replace('<script type="module" src="./assets/index-D_qQMMfq.js"></script>', script_tag)

# Write out the hybrid model
with open(html_path, 'w', encoding='utf-8') as f:
    f.write(html)

print("HYBRID INJECTION DONE!")