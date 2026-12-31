# RFCish

RFCish is a minimal Hugo theme, focused on content and without JavaScript.

As the name suggests, it draws heavily on the look of RFCs in general.

## Features

Everything I need or think I need...

- Plain-text RFC layout ([RFC 7322](https://www.rfc-editor.org/rfc/rfc7322)): monospace (IBM Plex Mono, self-hosted, no third-party request), 72 columns, body indented by 3 columns
- RFC front matter: header block (status, other languages or Null, and category on the left; author, date and series on the right, category facing series), Abstract, Status of This Memo, Copyright Notice
- Lists of notes (home, sections, tags, categories, series): newest first, one line per note: title, dotted leader, date
- Table of contents and lists with dotted leaders, as in RFCs (`1.  Introduction ........ §`)
- Code blocks and tables drawn in ASCII frames (`+---+`), in pure CSS, with the actual `+`, `-` and `|` glyphs of IBM Plex Mono: the frame is never copied with the code and stays fluid on small screens
- Numbered sections with a "§" self-link on hover
- Numbered figures from images and titled code blocks; click to zoom without JavaScript; SVG diagrams invert in dark mode
- Responsive: compact header, table of contents and index on small screens
- Tags shown as `#tag` under the title
- Footnotes gathered in a "Footnotes" section
- Callouts (`> [!note]`), foldable or not, framed like the "Note:" paragraphs of RFCs
- Shortcodes for references, side notes and margin notes (from [Tufte CSS](https://edwardtufte.github.io/tufte-css/))
- Taxonomies: tags, categories and series
- Dark/light: follows user preferences, neutral dark mode
- Syntax highlighting based on Chroma, plus a built-in highlighter for shell code (`sh`, `bash`, `shell`, `zsh`, `console`), which also colours commands and options, and for KQL, SOL (Sekoia) and Splunk SPL (code blocks marked `kql`, `kusto`, `sol`, `spl`, `splunk` or `splunk-spl`; prefer `kusto` and `splunk-spl`, which Obsidian also colours), which Chroma does not know
- Links to the translated versions of a post, if available
- English and French interface (`i18n/`)

## Content organisation

Posts live at the root of `content/`, as simple files or page bundles:

```
content/
├── _index.md            text at the top of the home page (optional)
├── my-post.md           → /my-post/
├── other-post/
│   ├── index.md         → /other-post/
│   └── schema.png
└── about.md             standalone page: "layout: about" in its front matter
```

The home page lists every page at the root of `content/`, newest first,
except standalone pages (`layout: about`, rendered as text only) and pages
with `hidden: true`. To list the pages of a section too, name it in
`params.mainSections`:

```toml
[params]
  mainSections = ["notes"]
```

Moving existing posts from `content/posts/` to `content/` changes their
URL from `/posts/my-post/` to `/my-post/`. Keep the old address working
with an alias in the post's front matter, which Hugo turns into a redirect:

```yaml
aliases: ["/posts/my-post/"]
```

## Configuration

```toml
[params]
  author = "A. Martin"           # default author of posts, <meta name="author">
  description = "..."           # <meta name="description"> of pages without one
  keywords = "hugo, rfc"        # <meta name="keywords"> of pages without tags
  favicon = "/img/favicon.ico"
  subtitle = "..."              # text under the site title (Markdown)
  ShowThemeInfo = true          # "Powered by Hugo with RFCish" in the footer
  toc = false                   # table of contents in every post
  imageMaxWidth = 1440          # wider images are resized (see "Image weight")
  # mainSections = ["notes"]    # sections listed on the home page
  # marginNoteInd = "*"         # marker of margin notes

[taxonomies]
  category = "categories"
  series = "series"
  tag = "tags"

[markup.highlight]
  noClasses = false             # the theme brings its own syntax colours
[markup.goldmark.parser]
  wrapStandAloneImageWithinParagraph = false   # images as numbered figures
[markup.goldmark.extensions.extras.mark]
  enable = true                 # ==highlight==
```

`exampleSite/hugo.toml` is a complete configuration, with two languages.

## Front matter

```yaml
title: "..."
date: 2026-11-20        # header and lists
author: "A. Martin"     # header and <meta name="author">, default site author
description: "..."      # <meta name="description">, and the Abstract if empty
abstract: "..."         # Abstract section, default .Description
status: "..."           # Status of This Memo text, default from i18n
memo: false             # skip the generated Status and Copyright sections
toc: true               # table of contents
hidden: true            # published but left out of every list
draft: true             # status DRAFT, built only with hugo -D
tags: ["..."]           # "#tag" under the title, <meta name="keywords">
categories: ["..."]     # header, left column (the first one)
series: ["..."]         # header, right column (the first one)
layout: about           # standalone page: text only, not listed
```

The status in the header is PUBLISHED, or DRAFT for a draft. Tags also
fill `<meta name="keywords">`.

Headings marked `{.nocount}` inside the body are not seen by the table of
contents, so they would shift its numbering: keep them out of the body.

## Figures

Standalone images and code blocks with a title become numbered figures.
This needs, in the site config:

```toml
[markup.goldmark.parser]
  wrapStandAloneImageWithinParagraph = false
```

```markdown
![Alt text](diagram.svg "Caption")

    ```text {title="Caption"}
    ...
    ```
```

### Where images are looked up

1. Next to the note, when the note is a page bundle (`my-note/index.md`).
2. In a shared `img` folder: any link whose path contains `img/` is read from
   there, whatever comes before it (`x.png`, `img/x.png`,
   `../../static/img/x.png` and `/img/x.png` all give `/img/x.png`).
   The file is taken from `assets/img` if it exists there, otherwise from
   `static/img`. A missing image is reported as a warning when the site is
   built.
3. Any other URL is used as is.

### Image weight

Images of the page bundle or of `assets/img` (PNG, JPEG, WebP, TIFF, BMP)
are converted to WebP at build time, and resized when wider than
`imageMaxWidth` (default 1440 pixels):

```toml
[params]
  imageMaxWidth = 1440
```

The zoom overlay and its "Open the original file" link keep the untouched
file. Files in `static/img` are published as they are, but their width and
height are read at build time. Every image carries its width and height, so
the page keeps its layout while images load. SVG and GIF files are never
converted. Hugo caches converted images in `resources/_gen`; committing that
folder speeds up builds on CI.

SVG images, or any image link ending with `#diagram`, are treated as
black-on-transparent diagrams and inverted in dark mode. Other images are
framed as photos.

Clicking a figure opens it full screen, without JavaScript: the figure links
to a `:target` overlay, and clicking anywhere on the overlay closes it. On
small screens the image is shown at its natural size and can be panned.
The overlay also links to the original file. Each zoom adds a history entry,
so the back button closes it too; the Escape key does not.

Tables are wrapped in a box that scrolls horizontally on narrow screens
(`render-table.html`).

## Shortcodes

References in the RFC style: an entry `[LABEL]` where the shortcode is,
cited in the text with a plain link to `#ref-<label in lowercase>`:

```markdown
See [[RFC7322]](#ref-rfc7322).

{{</* reference "RFC7322" */>}}Flanagan, H. and S. Ginoza, "RFC Style Guide", RFC 7322, September 2014.{{</* /reference */>}}
```

Side notes and margin notes go in the right margin on wide screens; below
1300 px they unfold when the reader clicks their marker.

```markdown
A sentence.{{</* sidenote */>}}A numbered note: (1), (2)…{{</* /sidenote */>}}

Another sentence.{{</* marginnote ind="†" */>}}A note without a number.{{</* /marginnote */>}}
```

The marker of a margin note is `ind`, then `marginNoteInd` under `[params]`,
then `*`.

## Writing in Obsidian

The theme understands the Obsidian syntax that has a Markdown equivalent:

- Callouts `> [!note]`, `> [!warning] Title`, folded `> [!tip]- Title`,
  open but foldable `> [!tip]+ Title`
- Highlights `==text==` (enable `markup.goldmark.extensions.extras.mark`)
- Task lists `- [ ]` / `- [x]`
- Image size `![Alt|300](image.png)`
- Relative links between notes, with or without `.md`, spaces encoded as `%20`,
  and heading anchors as Obsidian writes them (`#My%20Heading`)

Obsidian settings that keep notes compatible with Hugo:

- Open the Hugo site folder itself as the vault, so that Obsidian sees both
  `content/` and `assets/img/`. In "Files and links", add `public/`,
  `resources/` and `themes/` to "Excluded files".
- Files and links: turn off "Use [[Wikilinks]]", set "New link format" to
  "Relative path to file", set "Default location for new attachments" to
  "In the folder specified below" and the folder to `assets/img`.
  Notes stay simple files (`content/my-note.md`), and Obsidian writes
  image links such as `../assets/img/schema.png`, which the theme maps to
  `/img/...`. Images in `assets/img` are optimised (see "Image weight");
  `static/img`
  still works, with the files published as they are.
- Editor: turn on "Strict line breaks", so that a single line break is not
  shown as a new line in Obsidian while Hugo joins the lines.

Not supported: `[[wikilinks]]` and `![[embeds]]`, `%%comments%%` (use
`<!-- -->`), and the Obsidian `aliases` property, which Hugo reads as
redirects: rename it or remove it.

## Translations

Every text the theme displays comes from `i18n/en.toml` and `i18n/fr.toml`
(section titles, header block labels, figure captions, footer, callout
labels). To change a wording, copy the key into `i18n/<lang>.toml` in your
site: your file wins over the theme's. Labels followed by a colon include
it, so French gets its non-breaking space before the colon. `none` is the
value shown for an empty category or series (default "Null").
`dateMonthYear` is a Go date layout; Hugo translates the month names.

## Demo

https://demo-rfcish.netlify.app/

## Installation

Requires Hugo 0.158.0 or later (tested up to 0.170.1). The standard edition is enough, extended is not needed.

Languages use the current configuration keys: `locale` and `label` (they replace `languageCode` and `languageName`, deprecated since Hugo 0.158).

```bash
$ hugo new site demo
$ cd demo/themes
$ git clone https://github.com/6r3g/hugo-theme-rfcish
$ cd ..
$ cp -r themes/hugo-theme-rfcish/exampleSite/* ./
$ hugo server --disableFastRender
```

## Changing the font

The stylesheet is `assets/css/main.css`: Hugo gives it a new name each time
it changes, so readers never get an old copy from their cache. To change it
for one site, copy it to `assets/css/main.css` in the site.

The text font is set by `--font-text` at the top of `assets/css/main.css`,
and its files are declared by the `@font-face` rules just above it. The
ASCII frame of code blocks and tables is drawn with the `+`, `-` and `|`
glyphs of that font, so it has to be regenerated after a font change:

```sh
pip install fonttools brotli
python3 tools/make-ascii-frame.py static/fonts/my-font-regular.woff2
```

The script reads the regular face of the font (.ttf, .otf, .woff or
.woff2) and rewrites the frame in `assets/css/main.css` (or in the
stylesheet given as a second argument). Use a monospace font: the script
warns when the three glyphs do not have the same width.

## Credits

- [Plain theme](https://github.com/AngeloR/plain-hugo-theme) by AngeloR, from which RFCish was forked
- [Tufte CSS](https://edwardtufte.github.io/tufte-css/) by Dave Liepmann (MIT): side notes and margin notes
- IBM Plex Mono (Copyright 2017 IBM Corp.) is licensed under the SIL Open Font License 1.1, see `static/fonts/IBM-Plex-Mono-OFL.txt`. The fonts are served by the site itself, from the Fontsource builds. The ASCII frame in `main.css` uses the outlines of three of its glyphs.
