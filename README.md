# Phil Andreou Warehouse website

Static multi-page site for Phil Andreou Warehouse & Shelving Solution Providers. Open `index.html` in a browser, or serve the folder with any static host (for example GitHub Pages from the repo root).

- `css/`, `js/`, `img/`: shared styles, scripts (GSAP, ScrollTrigger and Lenis bundled locally) and photography.
- `gen/`: generator for the inner pages. `python3 gen/build.py` rewrites the category, product, news, about, services, projects, stores, contact, careers and legal pages from `gen/data.py`. `index.html` is edited by hand.
