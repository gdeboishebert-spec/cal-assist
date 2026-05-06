import json

with open('Dashboard.html', 'r', encoding='utf-8') as f:
    html_content = f.read()

escaped_html = json.dumps(html_content)

with open('Dashboard_standalone.html', 'r', encoding='utf-8') as f:
    standalone = f.read()

prefix = '<script type="__bundler/template">\n'
suffix = '\n  </script>'

start_idx = standalone.find(prefix) + len(prefix)
end_idx = standalone.find(suffix, start_idx)

new_standalone = standalone[:start_idx] + escaped_html + standalone[end_idx:]

with open('Dashboard_standalone.html', 'w', encoding='utf-8') as f:
    f.write(new_standalone)

print("Patched Dashboard_standalone.html")
