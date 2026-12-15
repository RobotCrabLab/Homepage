# Homepage

Breadboard Bay: my personal site, with portfolio, resume, photography and blog. It's built with Jekyll and published by GitHub Pages at **https://breadboardbay.com/**.

Every change committed to `main` rebuilds the site automatically within a minute or two. You can watch the build in the **Actions** tab.

## Where things live

| To change…                    | Edit this                          |
| ----------------------------- | ---------------------------------- |
| Your name, tagline, email, links | `_config.yml`                    |
| The home page                 | `index.html`                       |
| Resume                        | `_data/resume.yml`                 |
| Photography page              | `_data/photos.yml` (photos in `assets/images/photography/`) |
| Projects                      | one file per project in `_projects/` |
| Blog posts                    | one file per post in `_posts/`     |
| (both appear together on the Posts page, newest first, and the four newest on the home page) | |
| Colors and fonts              | `assets/css/style.css` (top of file) |
| The full-size photo viewer    | `assets/js/site.js`                |
| The Monterey Bay chart        | `_tools/chart/bay.py` draws `_includes/bay-chart.svg` |
| Images                        | upload to `assets/images/`         |

## Older versions

The site as it was before the December 2026 redesign (the boater ID card and the animated bay) is on the branch `backup/boater-id-site-2026-12-15`.

## Add a project

Create a file in `_projects/`, for example `_projects/my-project.md`:

```
---
date: 2026-11-20          # where it sits among the posts
title: My project
summary: One sentence about what it is.
year: 2026
status: Finished          # or In progress, Paused…
tools: [Python, Arduino]
link: https://github.com/RobotCrabLab/my-project   # optional
image: /assets/images/my-project.jpg                # optional
---

Write about the project here in Markdown.
```

## Add a photo

Resize it to about 2000px wide and save a second copy about 900px wide with `-sm` on the end of the name (for example `great-egret.jpg` and `great-egret-sm.jpg`). Upload both to `assets/images/photography/`, then add a block to `_data/photos.yml`:

```
- file: great-egret.jpg
  title: Great egret
  note: Optional second line
  alt: A short description of the photo
  wide: true            # only for landscape shots
  home: true            # only to show it on the home page too (three works best)
  width: 2000
  height: 1333
```

## Write a blog post

Create a file in `_posts/` named with the date first, like `_posts/2026-11-02-first-real-post.md`:

```
---
title: First real post
summary: One sentence shown under the title in the list of posts.
tags: [electronics]
---

The post text goes here.
```

Posts dated in the future won't appear until that date.

## Custom domain

The site is served at `breadboardbay.com` (registered at Namecheap). Namecheap's Advanced DNS has four A records for `@` (185.199.108.153, 185.199.109.153, 185.199.110.153, 185.199.111.153) and a CNAME for `www` pointing to `robotcrablab.github.io`. The `CNAME` file in this repo holds the domain, and `_config.yml` has `baseurl: ""`.
