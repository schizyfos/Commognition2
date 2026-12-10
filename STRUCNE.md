celá automatická reťazová reakcia po publikovaní nového článku na Substacku:
1. Hodinový spúšťač (cron: '0 * * * *'): Najneskôr do 60 minút od publikovania sa sám spustí workflow na GitHube.
2. Zber a zatriedenie (build_tree.py): Stiahne nový článok (primárne cez API so skutočnou sekciou, prípadne cez RSS zálohu), zapíše ho do tree_cache.json a umiestni ho na úplný začiatok príslušnej sekcie v README.md.
3. Prestavba a nasadenie: Markmap vygeneruje aktualizovaný index.html, robot uloží zmeny do main a GitHub Pages do minúty nasadí živú verziu.
