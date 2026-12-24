# Project 3 — Personal Blog (Django)

A public personal blog built with Django: visitors meet the author and read every dated post without signing in; signed-in users publish posts; only the post's owner can edit it.

## Requirements
- Python 3.10+ (tested on 3.13)
- Django 5.2 (`pip install -r requirements.txt`)

## Run locally
```bash
cd project3-blog
python -m venv .venv
# Windows: .venv\Scripts\activate   |   macOS/Linux: source .venv/bin/activate
pip install -r requirements.txt
python manage.py migrate
python manage.py seed_demo          # creates demo accounts + 2 initial posts
python manage.py runserver
```
Open <http://127.0.0.1:8000/>. Admin site: <http://127.0.0.1:8000/admin/>.

> You can also create the superuser manually with `python manage.py createsuperuser` and add posts in `/admin/`; the admin form automatically sets `owner` to the logged-in superuser.

## Demo accounts (created by `seed_demo`)
| Username | Password | Role |
|---|---|---|
| `admin` | `admin123456` | Django superuser (`/admin/`) |
| `Mina` | `mina123456` | Author of the two initial posts |
| `Kai` | `kai123456` | Second account for ownership test |

## Structure
- `Blog/` — Django project (`settings.py`, `urls.py`)
- `blogs/models.py` — `BlogPost(title, text, date_added, owner)`
- `blogs/forms.py` — `NewPostForm` and `EditPostForm` (two separate forms)
- `blogs/views.py` — public `home`/`post_detail`, `@login_required` `new_post`, owner-checked `edit_post`
- `blogs/templates/blogs/` + `blogs/static/blogs/style.css` — pages and styling
- `blogs/tests.py` — 4 acceptance tests for the guest / Mina / Kai access rules
- `evidence/` — page-flow illustration and screenshots of the working site

## Access rules
1. Guest can open `/` and every `/posts/<id>/` (all posts public).
2. Guest visiting `/posts/new/` or `/posts/<id>/edit/` is redirected to `/login/`.
3. Signed-in user publishes via `NewPostForm` (`owner = request.user`), and edits their own post via `EditPostForm(instance=post)` — the same row is updated.
4. `edit_post` compares `post.owner` with `request.user` **before** processing the form; a different account receives HTTP 403 and the database row is unchanged.

## Verify
```bash
python manage.py test blogs
```
