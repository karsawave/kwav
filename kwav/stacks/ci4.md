# Stack: CodeIgniter 4

## Detection

A `spark` file at the root and `app/Config/App.php`. `composer.json` contains `codeigniter4/framework` or `codeigniter4/appstarter`.

## Key locations

- Routes: `app/Config/Routes.php`
- Global filters: `app/Config/Filters.php`
- Controllers: `app/Controllers/`
- Models: `app/Models/`
- Views: `app/Views/`
- Migrations: `app/Database/Migrations/`
- Environment: `.env` (`CI_ENVIRONMENT`), `app/Config/Boot/production.php`
- Web root: `public/`

## Typical findings

- `$db->query("... " . $this->request->getGet('x'))` with no binding.
- `echo $var` in views with no `esc()`.
- `'csrf'` not enabled in `$globals['before']` in `Filters.php`.
- `CI_ENVIRONMENT = development` in the production `.env`.
- `$model->find($id)` from input with no `where('user_id', ...)`.
- `$allowedFields` too broad or `protectFields = false`.
- Auto routing (`$routes->setAutoRoute(true)`) exposing controller methods.

## Built-in features for permanent fixes

- **CSRF:** enable `'csrf'` in `Filters.php` `$globals['before']`, use `csrf_field()` in forms.
- **Safe queries:** Query Builder (`$builder->where('id', $id)`) or bindings `$db->query('... WHERE id = ?', [$id])`.
- **Escaping:** `esc($var)`, `esc($var, 'attr')`, `esc($var, 'js')`.
- **Auth:** CodeIgniter Shield (`codeigniter4/shield`) for login, throttling, and groups/permissions.
- **Validation:** `$this->validate($rules)` or `$validation->setRules()`, rules in `app/Config/Validation.php`.
- **Mode:** `CI_ENVIRONMENT = production`.
- **Migrations:** `php spark migrate`, a `down()` method in every migration.
- **Security headers:** the `secureheaders` filter.
- **Throttling:** the `Throttler` service in a filter.
