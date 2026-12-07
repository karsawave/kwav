# Stack: Laravel

## Detection

An `artisan` file at the root and `laravel/framework` in `composer.json`.

## Key locations

- Routes: `routes/web.php`, `routes/api.php`
- Middleware: `bootstrap/app.php` (Laravel 11+) or `app/Http/Kernel.php`
- Controllers: `app/Http/Controllers/`
- Form Requests: `app/Http/Requests/`
- Policies: `app/Policies/`
- Models: `app/Models/`
- Views: `resources/views/`
- Migrations: `database/migrations/`
- Config: `config/`, `.env`

## Typical findings

- `DB::raw($input)`, `whereRaw("... $x")`, `orderByRaw($request->sort)`.
- `{!! $var !!}` in Blade for user data.
- `Model::find($id)` in a controller with no `$this->authorize()` or Policy.
- `$guarded = []` with no field validation, or `$request->all()` straight into `create()`.
- `APP_DEBUG=true` in production.
- Relations called in Blade loops (`$order->user->name`) with no `with()`.
- Slow work (email, PDF) in the request with no queue.
- `$hidden` missing `password`, `remember_token` on models returned as JSON.

## Built-in features for permanent fixes

- **Authorization:** Policies and Gates, `$this->authorize('view', $order)`, `can` middleware.
- **Mass assignment:** explicit `$fillable`, `$request->validated()`.
- **Validation:** Form Requests.
- **API auth:** Sanctum (tokens with `expiration`, `abilities`).
- **N+1:** eager loading `with()`, `Model::preventLazyLoading()` in `AppServiceProvider` for non-production.
- **Debug:** `APP_DEBUG=false`, `APP_ENV=production`.
- **Background work:** queues (`ShouldQueue`), `php artisan queue:work`, `tries` and `backoff`.
- **Throttling:** `throttle:` middleware, `RateLimiter::for()`.
- **CSRF:** `@csrf` in forms, `VerifyCsrfToken` middleware active.
- **Escaping:** `{{ }}` in Blade.
- **Transactions:** `DB::transaction(fn () => ...)`.
- **Responses:** API Resources to choose fields.
