# Phil Andreou Warehouse website

Static multi-page site for Phil Andreou Warehouse & Shelving Solution Providers. Open `index.html` in a browser, or serve the folder with any static host (for example GitHub Pages from the repo root).

- `css/`, `js/`, `img/`: shared styles, scripts (GSAP, ScrollTrigger and Lenis bundled locally) and photography.
- `gen/`: generator for the inner pages. `python3 gen/build.py` rewrites the category, product, news, about, services, projects, stores, contact, careers and legal pages from `gen/data.py`. `index.html` is edited by hand.

## Publishing to Wix

The live site is a Wix Headless site (ID `8a0d282a-345c-4751-8c26-6b50355e9964`, linked in `wix.config.json`): https://phil-andreou-warehou-avocadots-1409.wix-site-host.com

The flow is Claude -> GitHub -> Wix. Every change is committed and pushed to `main` first, then Claude publishes `main` to Wix through the Wix connector. No API keys are stored anywhere.

- Wix imports GitHub's zip of `main`, so what goes live is exactly what is on `main`.
- Paths marked `export-ignore` in `.gitattributes` (`gen/`, this README, `.github/`, `wix.config.json`) are left out of that zip and never published.
- Each publish replaces the whole site, so a file deleted here disappears from Wix too. Wix's limit is 20 MiB for all files together.
