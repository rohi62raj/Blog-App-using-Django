# Django Blog

A complete blog application built with Django demonstrating core web development fundamentals.

## Features

- **User Authentication** — Register, login, logout
- **Blog Posts** — Create, read, update, delete (CRUD)
- **Comments** — Authenticated users can comment on posts
- **Categories** — Filter posts by category
- **Dashboard** — View your posts and stats
- **Pagination** — Paginated post list
- **Admin Panel** — Full Django admin for all models
- **Responsive Design** — Works on desktop and mobile

## Django Concepts Demonstrated

| Concept | Implementation |
|---|---|
| Models & ORM | `Post`, `Comment`, `Category` with ForeignKey relationships |
| Class-Based Views | `ListView`, `DetailView`, `CreateView`, `UpdateView`, `DeleteView` |
| Function-Based Views | `register`, `add_comment` |
| Forms (ModelForm) | `PostForm`, `CommentForm`, `RegisterForm` |
| Template Inheritance | `base.html` → child templates |
| User Authentication | Django auth + custom registration |
| Mixins | `LoginRequiredMixin`, `UserPassesTestMixin` |
| Admin Customization | `list_display`, `search_fields`, `list_filter`, `prepopulated_fields` |
| Static Files | Custom CSS |
| URL Namespacing | `app_name = 'blog'` with named URLs |
| Pagination | `paginate_by` in ListView |
| Slug Fields | Auto-generated slugs for SEO-friendly URLs |
| Messages Framework | Success/error notifications |

## Setup Instructions

### 1. Create and activate virtual environment

```bash
python -m venv env
env\Scripts\activate        # Windows
# source env/bin/activate   # Mac/Linux
```

### 2. Install dependencies

```bash
pip install -r requirements.txt
```

### 3. Run migrations

```bash
python manage.py makemigrations
python manage.py migrate
```

### 4. Create superuser (for admin access)

```bash
python manage.py createsuperuser
```

### 5. Run the server

```bash
python manage.py runserver
```

### 6. Open in browser

- **Blog**: [http://127.0.0.1:8000/](http://127.0.0.1:8000/)
- **Admin**: [http://127.0.0.1:8000/admin/](http://127.0.0.1:8000/admin/)

## Project Structure

```
Project/
├── manage.py
├── requirements.txt
├── README.md
├── blogproject/            # Project configuration
│   ├── settings.py
│   ├── urls.py
│   ├── wsgi.py
│   └── asgi.py
└── blog/                   # Blog application
    ├── models.py           # Post, Comment, Category
    ├── views.py            # CBVs and FBVs
    ├── forms.py            # PostForm, CommentForm, RegisterForm
    ├── urls.py             # URL patterns
    ├── admin.py            # Admin registrations
    ├── apps.py
    ├── templates/
    │   ├── base.html
    │   ├── blog/
    │   │   ├── post_list.html
    │   │   ├── post_detail.html
    │   │   ├── post_form.html
    │   │   ├── post_confirm_delete.html
    │   │   └── dashboard.html
    │   └── registration/
    │       ├── login.html
    │       └── register.html
    └── static/
        └── blog/css/style.css
```
