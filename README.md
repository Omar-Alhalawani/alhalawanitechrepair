# Alhalawani Tech Solutions

Static website for an independent device repair business in Ottawa, Ontario.

## Run locally

Run `python3 -m http.server 8080 --directory dist` and open http://localhost:8080. No packages, build step or environment variables are required.

## Deploy

Import this repository into Vercel with the project root at the repository root and the production branch set to `main`. The configuration in `vercel.json` serves only `dist/`. Use a team plan that allows commercial hosting.

## Maintain

- Edit the page in `dist/index.html`, styles in `dist/styles.css` and the repair options in `dist/script.js`.
- Repair requests are prepared locally. Customers can copy or download the text. No request goes to a server or inbox.
- The rendered artwork and font licences are in `dist/assets/`. The optional Blender source scripts live in `artwork/` and are separate from the website.
