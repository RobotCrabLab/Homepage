# Breadboard Bay: notes for Claude

Chris's personal site: portfolio, projects, blog, resume and bird photography. Jekyll,
live at breadboardbay.com (domain from Namecheap; `CNAME` file, `baseurl: ""`), published automatically from `main`.
Chris is an electronics technician in ocean research who also photographs birds.

In December 2026 he found the old site (a "boater ID" card, cartoon character and animated
breadboard sea life) a little too childish and chose this one: **professional, with a light nautical
touch**. Don't bring back cartoons, animated creatures or novelty labels unless he asks.

## The design: a harbor chart
- The colors are a printed nautical chart's: white for deep water, two blues for shallower water, buff for
  land, dark ink, and a muted brick red (`#A13D2D`) for anything to notice (links, buttons, the current page). It is the only accent. Chris
  wants it muted and stylized: never pink (in dark mode either) and never a bright, plain red. All colors are variables at the top of `assets/css/style.css`, with a night version for dark
  mode, which follows the device's setting (no switch on the site). Check both.
- Type: Libre Franklin for everything, and Libre Caslon Text italic only for names written on water in the
  chart. Both are served from `assets/fonts/`.
- Square corners, thin blue rules, no shadows, no cards, no gradients. Every page ends in the buff "shore" footer.
- **The chart** (`_includes/bay-chart.svg`) is the one big picture, at the top of the home page. Its shoreline is
  real (GSHHG full resolution); the depth contours are stylised, cut along the approximate courses of the Monterey, Soquel and
  Carmel canyons, and aren't real soundings. Redraw it with `_tools/chart/bay.py`, not by hand. Its colors and lettering are in
  section 5 of the stylesheet; on phones the lettering is larger.
- **Breadboards:** the engineering drawing in the "Welcome to Breadboard Bay" post
  (`_includes/breadboard-drawing.svg`) is the one piece of breadboard art still in use. It uses the text color.
- For new art, show a mockup (or a few options) before building the final version.

## Pages
- Header on every page: the name, then Home, Resume, Photography, Posts (the current one underlined). On phones the links
  sit on one row under the name; they must still fit at 320px wide.
- **Home** (`index.html`): headline, introduction (the `summary:` in `_data/resume.yml`) and two
  buttons beside the chart (above it on tablets and phones); Electronics, Science and Leadership; the photos marked `home: true`
  in `_data/photos.yml`; the titles of the four newest posts.
- **Resume:** all from `_data/resume.yml`. The PDF behind "Download PDF" (`assets/chris-resume.pdf`) is made from the
  page by `_tools/preview/resume_pdf.py`, two US Letter pages, plus the `summary:` (not on the Resume page itself). Rerun it and commit
  the PDF whenever `_data/resume.yml` changes; it stops with an error if it would run past two pages.
- `summary_ocean:` in `_data/resume.yml` is a backup of Chris's earlier, ocean-focused introduction. Keep it; it isn't shown.
- **Say things once:** Chris doesn't want the same text on two pages. Jobs, education, certifications and the publication
  are only on Resume, and post summaries only in the `/posts/` list.
- **Photography:** photos share rows in proportion to their shape, same height across a row and never cropped.
  Selecting one opens it full size (`site.js`, the site's only script).
- **Posts:** blog posts (`_posts/`) and projects (`_projects/`) are one category. `/posts/` lists both, newest
  first, with each one's `summary:` and a project's status. Both live at `/posts/<name>`. A project needs a `date:`.
- **Short addresses:** `/resume`, `/photography`, `/posts/`, `/posts/<name>`. The host serves `resume.html` as `/resume`. Don't
  give a page a folder with the same name as a `.html` page.
- `_config.yml` gives every page a default `image:` (the link preview, `assets/images/share.png`). It's a map with a `path`, so
  templates check `image.path == nil` to tell a post's own picture from it.

## Working with Chris
- Preview every change with screenshots (phone, computer, phone in dark mode), then
  push to `main` unless he asks to review first. Tell him what changed in a line or two.
- Preview tools: `_tools/preview/shoot.py` builds the site without Ruby and takes the
  screenshots (setup steps are at the top of the file). The RSS feed only exists in the published build.
- Keep edits minimal; change only what he asked. "N px" means pixels on the preview image he's looking at.
- He uses an iPhone, so Safari matters.
- Spell it "resume", with no accents, everywhere on the site.
- Never mention GitHub Pages anywhere on the site.
- The stylesheet and `site.js` are linked with `?v=` and the build time, so phones don't keep an old copy.

## Backups (branches)
- `backup/boater-id-site-2026-12-15`: the whole site before this redesign, with all the old artwork.
- `backup/before-cleanup-2026-11-09` and `backup/mobile-layout-2026-11-02`: earlier versions of that design.
