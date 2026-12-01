# EngressionTS Documentation Website

This directory contains the Next.js documentation website for **EngressionTS** (see the [root README](../README.md) for package overview, installation, and citation).

## Tech Stack

- **Next.js 16** (App Router) & **React 19**
- **TypeScript**
- **Tailwind CSS v4**
- **KaTeX** for mathematical typesetting
- **Framer Motion** & **Lucide React** for UI animations and icons

## Local Development

Run all commands from the `website/` directory:

```bash
cd website
npm install
npm run dev
```

Open [http://localhost:3000](http://localhost:3000) in your browser.

### Other Scripts

- `npm run build` — Build the production bundle
- `npm run start` — Serve the production build locally
- `npm run lint` — Run ESLint checks

## Structure

- `src/app/` — Landing page (`page.tsx`) and dynamic documentation routes (`docs/[id]/page.tsx`)
- `src/components/` — Navigation, sidebar, code viewer, and terminal intro components
- `src/data/docsData.ts` — Structured documentation content, math formulations, and model API reference data
