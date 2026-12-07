# Stack: Django

## Detection

A `manage.py` file and `django` in `requirements*.txt`, `pyproject.toml`, or `Pipfile`.

## Key locations

- Settings: `<project>/settings.py` or `settings/` (often split into base, dev, prod)
- URLs: `urls.py`
- Views: `views.py`, `views/`; Django REST Framework: `serializers.py`, `viewsets`
- Models: `models.py`
- Migrations: `<app>/migrations/`
- Templates: `templates/`

## Typical findings

- `DEBUG = True` or a hardcoded `SECRET_KEY` in production settings.
- `ALLOWED_HOSTS = ['*']`.
- `raw()`, `extra()`, or `cursor.execute(f"...")` with user input.
- `|safe` or `mark_safe()` on user data in templates.
- `@csrf_exempt` on views that change data.
- Views with no `@login_required`/`LoginRequiredMixin`, DRF views with `AllowAny` where auth is needed.
- `Model.objects.get(pk=pk)` with no owner filter (IDOR).
- Relations used in loops or templates with no `select_related`/`prefetch_related` (N+1).
- DRF serializers with `fields = '__all__'` exposing sensitive fields.
- Missing `SECURE_*` and `SESSION_COOKIE_SECURE`/`CSRF_COOKIE_SECURE` settings.

## Built-in features for permanent fixes

- **Settings:** `DEBUG` and `SECRET_KEY` from the environment, `python manage.py check --deploy` for a settings audit.
- **Queries:** the ORM, or `cursor.execute(sql, params)` with parameters.
- **Escaping:** template auto-escaping, no `|safe` on user data.
- **CSRF:** `CsrfViewMiddleware` and `{% csrf_token %}`.
- **Auth:** `@login_required`, `LoginRequiredMixin`, `PermissionRequiredMixin`; DRF `permission_classes`.
- **IDOR:** `get_object_or_404(Model, pk=pk, owner=request.user)` or filtering the queryset by user.
- **N+1:** `select_related`, `prefetch_related`.
- **API fields:** explicit serializer `fields`, `read_only_fields`.
- **Security settings:** `SECURE_HSTS_SECONDS`, `SECURE_SSL_REDIRECT`, `SESSION_COOKIE_SECURE`, `CSRF_COOKIE_SECURE`, `SECURE_CONTENT_TYPE_NOSNIFF`.
- **Passwords:** the default PBKDF2 or Argon2 hasher, `AUTH_PASSWORD_VALIDATORS`.
