# Phil Andreou Warehouse website

Static multi-page site for Phil Andreou Warehouse & Shelving Solution Providers. Open `index.html` in a browser, or serve the folder with any static host (for example GitHub Pages from the repo root).

- `css/`, `js/`, `img/`: shared styles, scripts (GSAP, ScrollTrigger and Lenis bundled locally) and photography.
- `gen/`: generator for the inner pages. `python3 gen/build.py` rewrites the category, product, news, about, services, projects, stores, contact, careers and legal pages from `gen/data.py`. `index.html` is edited by hand.

## Publishing to Wix

The live site is a Wix Headless site (ID `8a0d282a-345c-4751-8c26-6b50355e9964`). The flow is: change the code here, push to `main`, then the site is published to Wix.

- What gets published is `git archive HEAD`: everything in the repo except the paths marked `export-ignore` in `.gitattributes` (`gen/`, this README, `.github/`).
- `.github/workflows/deploy-wix.yml` uploads that file set to Wix on every push to `main`, once the `WIX_API_KEY` secret and `WIX_ACCOUNT_ID` variable are set. Without them the job skips and Claude publishes through the Wix connector after each push.
- Keep the whole published site under 20 MiB (Wix's limit for static uploads).
