# Phil Andreou Warehouse website

Static multi-page site for Phil Andreou Warehouse & Shelving Solution Providers. Open `index.html` in a browser, or serve the folder with any static host (for example GitHub Pages from the repo root).

- `css/`, `js/`, `img/`: shared styles, scripts (GSAP, ScrollTrigger and Lenis bundled locally) and photography.
- `gen/`: generator for the inner pages. `python3 gen/build.py` rewrites the category, product, news, about, services, projects, stores, contact, careers and legal pages from `gen/data.py`. `index.html` is edited by hand.

## Publishing to Wix

The live site is a Wix Headless site (ID `8a0d282a-345c-4751-8c26-6b50355e9964`, linked in `wix.config.json`). The flow is: change the code here, push to `main`, and GitHub Actions publishes it to Wix.

- What gets published is `git archive HEAD`: everything in the repo except the paths marked `export-ignore` in `.gitattributes` (`gen/`, this README, `.github/`, `wix.config.json`).
- `.github/workflows/deploy-wix.yml` unpacks that into `dist/` and runs `wix release` with the Wix CLI on every push to `main` (or by hand from the Actions tab). It needs the repository secret `WIX_API_KEY`, a key from the Wix API Keys Manager with access to this site; without it the job skips.
- A release can hold at most 5,000 static files.
