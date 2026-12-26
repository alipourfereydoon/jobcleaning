# Clean Work — Django (Part 1 of N)

Static template: **Tooplate 2132 Clean Work** (Bootstrap 5) converted to Django.
This delivery is **Part 1 only**: project skeleton + homepage + trilingual switcher.
Other pages (About/Services/Contact/…) will be added section-by-section in later parts.

## Languages (fa / en / de)
- URLs: `/fa/` `/en/` `/de/` (default: `/en/`)
- Homepage top bar has three flag buttons: ایران 🇮🇷 (fa), انگلیس/UK 🇬🇧 (en), آلمان 🇩🇪 (de)
- Buttons POST to Django's `set_language`; Persian switches page to RTL.
- Flags are local SVGs in `static/flags/` (`ir.svg`, `gb.svg`, `de.svg`) — no external dependency.

## Run
```bash
pip install -r requirements.txt
python manage.py migrate
python manage.py compilemessages   # requires gettext; .mo files are pre-compiled in locale/ if available
python manage.py runserver
```
Open http://127.0.0.1:8000/ (redirects to /en/)

## Editing translations
Strings wrapped in `{% trans %}` in `templates/home.html`; edit `locale/fa|de/LC_MESSAGES/django.po`, then `compilemessages`.

## Structure
```
config/        settings/urls/wsgi (i18n_patterns)
core/          home view + urls + tests
templates/     home.html (converted from original index.html)
static/        css, js, images, fonts (from original) + flags/ + css/part1.css
locale/        fa, de translations (en = source)
```
