# CitySchool website

Static website for CitySchool, a Cambridge IGCSE school with campuses in Yangon and Taunggyi, Myanmar. Plain HTML, CSS and JavaScript.

Open `index.html` in a browser to see it. To put it online, upload everything except `source/` to any web host.

## Files

| Path | What it is |
| --- | --- |
| `index.html`, `academics.html`, `about.html`, `contacts.html`, `blogs.html` | Main pages |
| `blog-*.html` | Blog posts in English and Burmese |
| `style.css`, `site.js`, `img/` | Styles, script and images |
| `source/` | Optional scripts that write the HTML pages |

## Make a change

- **Styles, script or images:** edit `style.css`, `site.js` or the files in `img/`.
- **Words on one page:** edit that page's `.html` file.
- **Header, footer or a new blog post:** these appear on several pages, so edit `source/build.py` or `source/posts.py`, then run `python3 source/build.py` (Python 3.12 or newer).

Running the script replaces every `.html` page, including edits made by hand. Choose one way of working and stay with it.

## Good to know

- The contact form prepares an email for the visitor to send. It does not send messages by itself.
- The images are screen captures from the previous site. Replace them with the originals, keeping the same file names.
- Fonts load from Google Fonts: Gabarito, Figtree and Noto Sans Myanmar.
