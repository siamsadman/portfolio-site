# CLAUDE.md — Portfolio site build notes

Personal portfolio for a BI Developer / Reporting Analyst based in Dhaka, Bangladesh.
**It is a project-first portfolio site, no longer a CV page.** The CV exists as a
downloadable PDF (`public/Siam_Sadman_BI_Developer.pdf`, linked from the header and
Contact), but the site itself leads with the work.

- GitHub: https://github.com/siamsadman
- LinkedIn: https://www.linkedin.com/in/siam-sadman
- Live at: https://siamsadman.vercel.app

Career facts live in `CV_CONTENT.md` and `content/experience.ts`. Read them before
writing anything that states employers, titles, dates or metrics. (`CV_CONTENT.md` and the
CV PDF still carry the old Market Express wording and have not been refreshed yet.)

## Status

The redesign is **finished and live** at siamsadman.vercel.app (merged to `main` on
2026-11-24; the `redesign` branch is kept as history). The site is now maintained, not
under construction. The owner commits and pushes himself, so never commit or push on his
behalf. A push to any other branch gives a Vercel preview; a push to `main` is production.

**The approved redesign mockup wins any design conflict** with this file or with a
default. Do not reinterpret it.

## Stack

| | |
|---|---|
| Framework | Next.js 16.3.1, App Router, TypeScript |
| Styling | Tailwind CSS v4, tokens in `app/globals.css` |
| Theme | Light/dark, class-based toggle in the header, defaults to system preference |
| Fonts | Inter (body), Space Grotesk (headings), JetBrains Mono (kickers, chips) |
| Animation | CSS keyframes and a small `Reveal` wrapper (see Animations); Framer Motion installed but unused |
| Hosting | Vercel, Hobby plan; every push to a branch builds a preview |

No Three.js, no 3D. Not a requirement and not wanted.

## Design system

- **Tokens** live in `app/globals.css` (`:root` for light, `.dark` for dark) and are
  exposed to Tailwind through `@theme inline`: `background`, `panel`, `card`, `code`,
  `elevated`, `line`, `border`, `foreground`, `heading`, `secondary`, `muted`, `dot`,
  `accent`, `on-accent`. Use these names, never hard-coded hex, so both themes work.
  Accent is teal (`#0f766e` light, `#5eead4` dark).
- **Hero portrait** (December 2026): one cut-out, `public/portrait-dark.webp`, serves both
  themes; there is no separate light version any more (do not bring one back). The card
  behind it is a radial gradient from two CSS-only tokens, `--portrait-from` /
  `--portrait-to`: a soft cool ash in light (`#e4e9f1` → `#d5dce7`, chosen because a white
  card made the cut-out edges look off) and the old `elevated` → `card` navy in dark.
  The link-preview image is `public/og-image-v3.jpg` (set in `app/layout.tsx`); bump the
  file name when it changes so LinkedIn and WhatsApp fetch the new one. `og-image-v2.jpg`
  is kept only for previews cached before the switch.
- **Section kicker** — every section starts with `SectionHeading` (`kicker`, `title`,
  optional `intro`): a small mono uppercase label above the heading. Not numbered any more.
- **Primary button** is the accent-filled rounded rectangle used by the Hero
  (`rounded-[10px] bg-accent … text-on-accent`). Read `Hero.tsx` and `ProjectDetail.tsx`
  before adding any button; do not invent a new shape.
- **Logo**: `components/Logo.tsx` is the SS monogram (open teal ring, first S in the heading
  colour, second S in the accent colour). It sits before the name in the header and reads
  the theme tokens, so it follows light and dark. The same shape is `app/icon.svg` (switches
  with the OS theme), plus `app/favicon.ico` (mid-tone, transparent) and `app/apple-icon.png`
  (dark background). Keep all of them in step if the mark changes. Do not replace it with
  plain text or a gradient mark.
- **Icons** are inline SVG components in `components/Icons.tsx` (no icon package). Add new
  ones there. Check both themes.
- Keep tokens and spacing centralised so the owner (skilled in UI/UX, works in Figma) can
  refine the visual layer himself.

## Animations

What exists today, and nothing else:

- **Hero pipeline animation** (Bronze → Silver → Gold → dashboard): pure CSS keyframes
  `flowDot`, `nodePulse`, `barGrow` with classes `.fl-dot`, `.fl-node`, `.fl-bar` in
  `app/globals.css`, used in `Hero.tsx`. Each runs a 3 s loop.
- **Reduced motion is respected**: `prefers-reduced-motion` turns off those animations,
  hides the flowing dot and disables smooth scrolling. Any new motion must do the same.
- **Scroll reveal**: `components/Reveal.tsx` (a small client wrapper using
  IntersectionObserver, styles under `[data-reveal]` in `app/globals.css`). A block fades
  in with a 16 px rise over 0.5 s, once. Content is fully visible in the server-rendered
  HTML; only after load does it hide blocks still below the fold. Blocks already on screen
  and visitors with reduced motion are left alone. Applied to `SectionHeading`, project
  cards (second card in a row delayed 70 ms), the Apsis block and timeline entries in
  Experience, the Skills table and the Credentials grid. Use `as="li"` / `as="dl"` to keep
  valid markup. To animate another block, wrap it in `<Reveal>`; do not write new motion code.
- **Layer connectors** on project pages: a horizontal line with a moving dot between the
  layer cards from tablet width up, and a short vertical line with a dot (`.fl-dot-v`)
  between the stacked cards on phones. Both are hidden for reduced motion.
- Smooth anchor scrolling (`scroll-behavior: smooth`, `scroll-padding-top: 5rem`) and a
  0.2 s background/colour transition when the theme toggles.
- Hover transitions on buttons and cards (`transition-colors` / `transition-opacity`).

**Deliberately not built:** parallax, animated number counters, page-load animation, and
animation on project detail bodies (only their headings reveal; screenshots must not
shift while being studied). `framer-motion` is still in `package.json` but nothing imports it any more (the unused
`ProofPoints.tsx` was deleted); remove it with `npm uninstall framer-motion` when convenient.
Any new motion must respect `prefers-reduced-motion`.

## Site structure (as built)

One scrolling homepage in this order (see `app/page.tsx`): **Hero → About → Projects →
Experience → Skills → Certifications & Education → Contact.** Projects comes before
Experience on purpose in the redesign. Do not reorder without being asked.

- **Hero**: kicker, headline "Enterprise reporting that people trust.", client line,
  one "View projects" button, certification chips, portrait, pipeline animation. The
  availability line is NOT in the hero (see below).
- **Projects**: filter chips (All / BI / Fabric / DE / Tableau via `category`), four cards
  visible, then a "See all 10 projects" button. Cards are data-driven.
- **Experience**: data-driven from `content/experience.ts`.
- Navigation is a scroll-to-section menu on one page; each project opens its own detail
  page at `/projects/<slug>`.
- Deferred, not built: experience detail pages, a separate `/projects` index.

## Projects are data-driven

All project content lives in `content/projects.ts`. The homepage maps `projectOrder` to
cards; one dynamic route, `app/projects/[slug]/page.tsx`, renders every detail page with
`components/ProjectDetail.tsx`. **Adding a project must never require a new component:**
drop images in `public/projects/<slug>/`, add one entry to `content/projects.ts`, add its
slug to `projectOrder`, commit, push.

`projectOrder` controls BOTH the homepage card order and the prev/next links on detail
pages. Current order (by strength, Fabric and engineering first, then Tableau, the Olist trio
kept together as parts 1 to 3):

1. `bts-fabric-pipeline` — BTS Airline On-Time Performance (Fabric lakehouse)
2. `opensky-fabric-rti` — Live Aircraft Data (Fabric Real-Time Intelligence)
3. `grid-shift` — Grid Shift (Fabric App). Slug differs from the repo `ember-fabric-app`.
4. `powerbi-report-kit` — Report Kit for Power BI (open-source tool for building reports with
   an AI assistant; product-style page, see below)
5. `olist-dbt-databricks` — Olist Pipeline (dbt on Databricks)
6. `f1-tableau-dashboard` — Formula 1 Season & Race (Tableau Public; the first Tableau
   project, own `tableau` category and filter chip)
7. `football-tableau-dashboard` — Euro & Copa América 2024: Match & Player Lab (Tableau
   Public, StatsBomb open data; the second Tableau project, kept next to F1)
8. `olist-sales` — Sales & Revenue Performance (Power BI, Olist part 1 of 3)
9. `olist-logistics` — Logistics & Delivery Performance (part 2 of 3)
10. `olist-customer-satisfaction` — Customer Experience & Satisfaction (part 3 of 3)

All ten pages use the **shared project template**. Project fields: card fields (`kind`,
`cardTitle`, `cardText`, `outcome`, `cardTags`, `category`, card image 1280×720 which is
also the social-share image) and page fields (`eyebrow`, `numbers`, `archHeading`,
`layers`, `archNote`, `diagrams`, `findingsHeading` / `findingsNote` / `findings`,
`screensHeading` / `screens`, `sections`, `downloadUrl` / `downloadLabel`, `docsUrl`,
`demoUrl`). Page order: header (buttons: GitHub, Live docs, Download .pbix, Watch demo,
Screenshots) → key numbers → architecture layers → diagrams → findings → sections →
screens → prev/next.

**Optional blocks for a tool rather than a dashboard** (only `powerbi-report-kit` uses them;
leave them out on a normal project): `heroImage` (large picture under the header),
`beforeLayers` (sections between the key numbers and the architecture), `beforeFindings`
(sections between the diagrams and the findings), the section type `steps` (numbered
steps, each with an optional full-width `image` or a `code` text with a copy button), and the
section type `parts` (cards with a visible lead and a body behind "Show more", via
`components/Disclosure.tsx`; the body holds text, `code` that scrolls sideways on a phone, a
`table` or an `image`; each part has an `id` so text can link to it).

Rendering notes: `renderInline` formats `**bold**`, `` `code` ``, `*italic*` and same-page
links `[text](#id)` in body
text, `archNote` and finding text, but **not** in `finding.title`. `CollapsibleList`
collapses at 4 items (only when there is more than one extra). Screenshots open in a
native `<dialog>` lightbox (`ZoomFigure`).

**Card `outcome` line** — one verified fact in accent colour under the card text, same
shape on every card (scale figure · result):

| Project | Outcome |
|---|---|
| BTS | 41.8M records · 71-period backfill, no failures |
| OpenSky | 54,587 events · 46,004 unique after cleaning |
| Grid Shift | 285,700 rows · 22 DAX measures |
| Report Kit | 160 guides · 900 numbers checked per test report |
| dbt | 25 models · 57 tests passing |
| F1 (Tableau) | 70 races · 9 checks matched the source |
| Football (Tableau) | 83 matches · 187 goals matched the scorelines |
| Sales | 98K orders · 7 data problems fixed |
| Logistics | 99,441 orders · 91.9% on time |
| Customer Satisfaction | 98,410 reviews · late orders score 1.73 lower |

Every number on every page was checked against the repo, the live page and, for the three
Olist dashboards, the open `.pbix` model through the Power BI Modeling MCP. Re-check
before changing one; never round up or inflate.

**The dbt on Databricks project — framing, settled.** A learning project on Databricks
Free Edition rebuilding the pipelines behind the three Olist dashboards. The page says
openly that the owner is new to dbt and Databricks and used AI (Claude) as a guide, and
states its limits (row filter tested with a simulated non-member only, Lakeflow stream
simulated, dashboard export untested on re-import). Do not add or reword dbt or Databricks
skills, or touch the CV, without the owner's explicit say-so.

**Report Kit — framing.** Made by the owner with AI, and the page says so: he led the project,
made the design decisions and tested it as the user; Claude wrote most of the files, guides
and scripts. All test data is made up. Never claim that it works with other AI assistants,
that it works offline, or that it has users, time savings or a link with Microsoft, and do
not use the Power BI logo. The guide, function and problem counts come from the kit's README
and change with its version (0.9 here).

**Positioning — settled, do not drift.** The hero, site title, bio and OG description
describe Power BI and reporting on purpose. The owner targets analyst and BI roles first,
MIS as fallback. Do not reposition around DP-700 or "Fabric Data Engineer" even though the
Fabric projects would support it.

Next planned projects: a SQL-focused project, then a Python-focused one.

## Adding a new project — step by step

Nothing else in the code changes. Work in this order.

1. **Gather the facts first, from the project itself** (repo README, the live work, the
   open model). Every number, count and date on the page must be verified against its
   source. Never round up, never invent, never claim something untested. State limits
   openly, the way the existing pages do ("I did not test…", "not verified").
2. **Images** go in `public/projects/<slug>/`. Use lower-case file names without spaces.
   The card image must be exactly 16:9 (1280×720); it is also the social-share image.
   Dark and light variants of a diagram use `darkSrc`. New diagrams: see "Project diagrams" below. Phone screenshots use
   `portrait: true`. Every image needs a meaningful `alt`.
3. **Add one entry** to the `projects` array in `content/projects.ts`, using the skeleton
   below. Fields marked *required* must exist; everything else is optional and a block is
   simply not shown when omitted.
4. **Add the slug to `projectOrder`** in the same file. That list controls the homepage
   card order and the previous/next links. A project missing from it will not appear.
5. **Check it**: `npx tsc --noEmit`, open `/projects/<slug>` on desktop and phone width in
   both themes, click every button, open every image, and read the page against the
   source one more time. Confirm the homepage card (and "See all N projects") look right.
6. **Update this file**: the project list under "Projects are data-driven", the outcome
   table, and the "10 projects" wording here, in `README.md` and in `Projects.tsx` copy if
   any of it counts the projects.

Skeleton (copy an existing entry of the same kind as a model: a Power BI dashboard like
`olist-sales`, a Fabric or pipeline project like `bts-fabric-pipeline`):

```ts
{
  slug: "my-project",                       // required, matches the images folder
  category: "bi",                           // required: "bi" | "fabric" | "de" | "tableau" (filter chips)
  kind: "Power BI",                         // required: small chip on the card image
  cardTitle: "Short card title",            // required
  cardText: "One or two sentences.",        // required
  outcome: "98K orders · 7 problems fixed", // required: scale figure · verified result
  cardTags: ["Power BI", "DAX"],            // required: 2 to 4 pills on the card
  title: "Full title for the page and browser tab", // required
  eyebrow: "Power BI · short label",        // mono label above the title
  summary: "Two or three sentences.",       // required
  tags: ["Power BI", "DAX", "T-SQL"],       // required: pills under the summary
  palette: "blue",                          // required by the type, not used visually
  repoUrl: "https://github.com/siamsadman/<repo>", // required
  docsUrl: "", demoUrl: "", downloadUrl: "", downloadLabel: "", // optional buttons
  cardImage: { src: "/projects/my-project/card.png", alt: "…" }, // required, 1280×720
  numbers: [{ big: "98K", label: "what it counts" }],  // key-number cards (3 is ideal)
  archHeading: "How it is built",
  layers: [{ label: "BRONZE", title: "…", text: "…", gate: "what was checked" }],
  archNote: "Optional paragraph under the layer cards.",
  diagrams: [{ src: "…", alt: "…" }],
  findingsHeading: "What validation found",
  findings: [{ big: "19 of 23", title: "…", text: "…" }],
  screensHeading: "The report",
  screens: { images: [{ src: "…", alt: "…" }], paragraphs: ["**Page name.** What it shows."] },
  sections: [{ type: "prose", heading: "…", paragraphs: ["…"] }], // also "list" and "gallery"
}
```

Writing rules for the copy: first person, plain, specific. Bold the lead phrase with
`**…**`, code with backticks. Findings are things the checks showed, including what
failed or was not investigated. Keep TOLL internal system names out. If the project
touches the CV, the hero or skills, ask the owner first.

## Project diagrams (light and dark)

Data model and architecture diagrams are drawn as PNGs, because the site cannot render
mermaid. Since December 2026 **every project page has at least one drawn diagram**, made by
a Python script in `scripts/diagrams/`, one per project slug, so it can be changed and
redrawn. Most scripts share `_lib.py` (themes, cards, connectors, `render()` writes both
files); the three Olist scripts also share `_olist_common.py` (the top pipeline strip). The
football and F1 scripts predate `_lib.py` and are standalone.

Real tool screenshots are kept **after** the drawing, as evidence: the Power BI model views
on the three Olist pages and the dbt lineage graph. Every box and count in a drawing was
checked against the project's own files (Fabric item definitions, SQL, dbt manifest, CSVs),
not only its README; keep it that way when redrawing.

- **Two files per diagram**, in the project's image folder: `data-model_light.png` as
  `src` and `data-model_dark.png` as `darkSrc` in the `diagrams` entry (same pattern as the
  BTS `architecture_light` / `architecture_dark`). The page swaps them with the theme toggle.
- **Site colours only**, copied from `app/globals.css`: light uses the `:root` tokens
  (background `#eef2f8`, cards `#ffffff`, border `#c5d0e0`, accent `#0f766e`), dark uses the
  `.dark` tokens (background `#0b1220`, cards `#101a2e`, border `#2a3a5c`, accent `#5eead4`).
  Accent is for arrows and the highlighted end cards. If the tokens change, change the `TH`
  dictionary in each script and redraw.
- **Size and resolution (keep these for every new diagram)**: lay out on a 1200-wide
  canvas (height to fit the content, 380 to 680 so far), draw at `S = 2` and **save at 2×
  without scaling down**, so every PNG is **2400 px wide**. `_lib.py` `save()` already does
  this; never add a `resize(...)` back. Keep the font sizes in `_lib.py` (title 20, body
  12 to 14.5, labels 10.5 on the 1200 canvas): they are what stays readable on the page.
  Files come out around 85 to 215 KB each.
- **Placement**: diagrams render one per row at full content width (the `diagrams` grid in
  `components/ProjectDetail.tsx` is a single column; do not bring back `sm:grid-cols-2`).
  Tap to enlarge opens the 2400 px file. Check a new page at phone width too.
- **Cache**: when a redraw keeps the same file name, the browser may show the old image;
  hard refresh (Ctrl+Shift+R) before judging it. Font: Inter.
- **Layout**: title and one-line source credit at the top, flow left to right
  (source → preparation → data model → dashboard pages), one or two lines of notes at the
  bottom (LODs, actions). Every count in a diagram must come from the data or the repo, like
  every other number on the site.
- **Redraw** from the repo root with the project's own Python, in `.venv` (ignored by git,
  holds Pillow only). Set it up once on a new computer:

  ```powershell
  Set-Location "L:\Python_Env\Portfolio_Website\portfolio-site"
  py -m venv .venv
  .venv\Scripts\python.exe -m pip install pillow
  ```

  Scripts that use `_lib.py` draw both themes in one run, with the Inter font installed in
  Windows (`C:\Windows\Fonts\Inter-VariableFont_slnt,wght.ttf`), so nothing else is needed:

  ```powershell
  .venv\Scripts\python.exe scripts\diagrams\powerbi-report-kit.py
  ```

  The standalone football and F1 scripts still need the separate Inter OTF files: set
  `INTER_DIR` to the folder that holds them, and run them with `site` and then `site-light`.
  If `INTER_DIR` is set, `_lib.py` uses those files too.
- The Report Kit page's title and card pictures (`hero-dark.png`, `card-dark.png`) are made
  by hand, not by its script.

- **New project**: copy the closest script that uses `_lib.py` (for example
  `olist-sales.py`, not the standalone football or F1 scripts), rename it to the new slug,
  change the boxes and text, run it once (it writes both themes at 2400 px), and add the `diagrams` entry with `src`,
  `darkSrc` and a meaningful `alt`. Check the page in both themes.
- `scripts/` holds tooling only; Next.js does not build or serve it.

## Do NOT build these

Considered and deliberately rejected. Do not add them, do not suggest them again:

- **Skill percentage bars** ("DAX 85%", "Backend Engineering 95%"). Self-assigned numbers
  with no basis; disliked by senior reviewers. The published SQL validation work
  demonstrates competence instead.
- **A "Services I provide" section.** Signals freelancer-for-hire, not candidate.
- **"24/7 Support", "Happy Clients", "Projects Done", satisfaction percentages, WhatsApp
  contact button.** Vendor positioning, wrong audience.

Framing throughout is **Experience** and **Projects** — never Services or Support.

## Accuracy rules — these are strict

- **Never invent CV content.** Titles, employers, dates and metrics come from
  `CV_CONTENT.md` only. If something is missing, stop and ask. Never write placeholder
  achievements that read as real.
- **Never inflate a claim.** The owner is scrupulously honest and will correct anything
  overstated. Re-check any capability claim before it goes on the site. Do not call a
  bridge-heavy model a "star schema" when it isn't.
- **The owner undersells himself.** Probe for specifics rather than accepting vague
  framing, and do not let AI-assisted work be discounted — but never compensate by
  overstating.

### Confidentiality — this is a public site

- **Keep TOLL Australia internal system and portal names out of anything published.**
  Describe them generically ("three internal client portals").
- The BATB custom data extraction panel was built by Apsis's dev team, **not** by the
  owner. Do not credit it to him.

### Employer vs client — the one place this site could make a false claim

The employer is **Apsis Solutions Limited**. BATB, Arnott's and TOLL were *Apsis's
clients*. A client name must never be the top-level heading of an experience block. The
employer is the container; client engagements nest inside it, each labelled "Client
engagement". Full rule in `CV_CONTENT.md`.

### Bio line — use verbatim, do not reword

> BI Developer and Reporting Analyst with 10+ years in enterprise reporting, building automated
> reporting pipelines and Power BI dashboards in production environments for clients
> including British American Tobacco Bangladesh, Arnott's Australia and TOLL Australia.

This line already appears across all three GitHub READMEs. Keep it consistent.

### Certifications — all held

- Microsoft Certified: Fabric Data Engineer Associate (**DP-700**) — October 2026
- Microsoft Certified: Fabric Analytics Engineer Associate (**DP-600**) — August 2026
- Microsoft Certified: Power BI Data Analyst Associate (**PL-300**) — July 2026
- EF SET English Certificate — C1 Advanced

### Availability — contact section only

One quiet line in the **Contact** section, phrased exactly as:

> Currently open to new roles — Dhaka or remote.

**Not in the hero.** In the hero it reads as anxious, signals unemployment to a reader who
was not asking, and is the fastest thing on the site to go stale. Do not mention visa
sponsorship or EOR arrangements anywhere on the site.

## Markdown files in this repo

- `CLAUDE.md` (this file): the working rules. Keep it current when the design changes.
- `README.md`: what the site is, how to run it, how to add a project.
- `CV_CONTENT.md`: CV source text. **Not part of the redesign; do not edit it unless the
  owner asks.** It still carries the old Market Express wording, as does the CV PDF.
- `AGENTS.md`: written and re-added by `next dev`. Leave it as is.
- `bts-fabric-sections.md`: an early drafting note for the BTS page. The content now lives
  in `content/projects.ts`, which wins wherever the two differ.

## Environment

- **Windows 11, PowerShell, natively.** Node, git, Python and Power BI Desktop run in
  Windows. WSL exists only as Docker infrastructure for databases; never route work
  through it.
- Project root: `L:\Python_Env\Portfolio_Website\portfolio-site`
- Node v24.19.0 at `L:\nodejs`, npm cache at `L:\npm-cache` (C: is space-constrained)
- `main` auto-deploys to production on Vercel; other branches get preview URLs.
- Every PowerShell block starts with `Set-Location` to the project folder.
- Commit messages: use several `-m` flags (one per trailer line); pasting a multi-line
  commit breaks PSReadLine.

## Working style

- **One step at a time**, and say which choice you recommend whenever presenting a
  decision between options.
- Assume the owner is new to git and to JavaScript/React. Spell out commands.
- **Say when something is wrong or inconsistent.** Flagging is wanted. Design critique
  after each page is part of the routine.
- Accessibility basics are in place and must stay: skip-to-content link in `app/layout.tsx`,
  one `<main id="main">` per page (also on project pages and the 404), one `h1` per page,
  alt text on every image, 44 px minimum tap targets, visible focus rings, branded 404 at
  `app/not-found.tsx`. Text contrast was checked in both themes with no failures.
- The availability line "Currently open to new roles — Dhaka or remote." appears twice, in
  About and in Contact (the redesign mockup has it in both). Keep the wording identical.
- Verify before publishing: tsc (`npx tsc --noEmit`) passes, every project slug still
  present, pages load in both themes and at phone width.
- Don't publish content from untracked or internal files (for example
  `pipeline-settings-log.md`, `opensky-extras`) without asking.
- Written English is strong.

## Git rules learned the hard way

- **Never edit files on github.com.** Every web edit creates a commit the local repo lacks,
  the next push is rejected, and the live site drifts from local. This happened twice
  already. Edit locally, commit, push.
- If a push is rejected: `git fetch origin` → `git log --oneline origin/main` →
  `git pull --no-rebase` → resolve → push.
- Commit before starting significant work, so there is always a clean rollback point.
