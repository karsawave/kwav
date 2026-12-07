kwav · Karsa Wave Audit · all · test-project
kwav version: 1.0.0 · Date: 2026-12-07 · Mode: full
Detected stack: PHP 8 (plain PHP, PDO MySQL), server-rendered web app plus one JSON endpoint. No stack file matched, so every permanent fix is "concept, verify for your framework".
Skipped modules: seo: every page sits behind a session login check (orders.php:5, profile.php:5, invoice.php:5), so the login wall already prevents indexing. infra: no Dockerfile, compose, proxy config, or deploy scripts in the repo.

Status per module
| Module | Status | 🔴 | 🟠 | 🟡 | 🔵 |
|---|---|---|---|---|---|
| system | has findings | 0 | 0 | 1 | 0 |
| security | has findings | 3 | 2 | 2 | 0 |
| performance | has findings | 0 | 0 | 2 | 0 |
| code | has findings | 0 | 0 | 1 | 1 |
| test | has findings | 0 | 1 | 0 | 0 |
| db | has findings | 2 | 0 | 2 | 0 |
| ui | has findings | 0 | 0 | 1 | 1 |
| seo | ⚪ skipped | 0 | 0 | 0 | 0 |
| infra | ⚪ skipped | 0 | 0 | 0 | 0 |
| sdlc | has findings | 0 | 0 | 1 | 0 |
| privacy | has findings | 1 | 0 | 0 | 0 |
| docs | has findings | 0 | 0 | 1 | 0 |

Summary: 🔴 3 · 🟠 3 · 🟡 8 · 🔵 2

Component map
- Config: config.php (PHP constants, DB credentials, payment key)
- Data access: db.php (PDO singleton, MySQL)
- Pages: orders.php (order list, HTML), profile.php (email update form, HTML)
- JSON endpoint: invoice.php (invoice by id)
- Database: MySQL `toko` (tables used: orders, products, invoices, users)

Data flows
1. Order list: orders.php > db.php > orders, products
2. Email change: profile.php (POST) > db.php > users
3. Invoice fetch: invoice.php?id= > db.php > invoices

External integrations
- Payment provider: key defined at config.php:11, no call site found in the code. timeout: n/a, on failure: n/a

Risky features: upload no, public API no (invoice.php is session-only JSON), admin no, URL fetch no, payment yes (key only, no flow in code), self-host unknown

**🔴 [CRITICAL] SQL injection in order search**
Module: security, db
Location: orders.php:13
Evidence:
    $q = $_GET['q'] ?? '';
    $sql = "SELECT * FROM orders WHERE user_id = $userId AND status LIKE '%" . $q . "%'";
    $orders = db()->query($sql)->fetchAll(PDO::FETCH_ASSOC);
Impact: Any logged-in user can read or modify any table (other users' orders, invoices, users) with a crafted `q`.
Quick mitigation: Remove the `q` filter until the query is parameterized.
Permanent fix: `prepare('SELECT ... WHERE user_id = ? AND status LIKE ?')` and bind `'%' . $q . '%'` (concept, verify for your framework). The leading `%` also prevents index use (db item 6), so consider an exact match on `status`.

**🔴 [CRITICAL] Invoice IDOR: any user can read any invoice**
Module: security, db, privacy
Location: invoice.php:11
Evidence:
    $id = (int) ($_GET['id'] ?? 0);
    $stmt = db()->prepare('SELECT * FROM invoices WHERE id = ?');
    $stmt->execute([$id]);
    ...
    echo json_encode($invoice);
Impact: A logged-in user can enumerate `id` and download every customer's invoice. `SELECT *` returns every column as JSON, including any personal or internal fields.
Quick mitigation: Add `AND user_id = ?` bound to `$_SESSION['user_id']`.
Permanent fix: Owner check in the query plus an explicit column list in the response (concept, verify for your framework). Return 404 when no row matches.

**🔴 [CRITICAL] Live payment key and DB password hardcoded**
Module: security
Location: config.php:10
Evidence:
    define('DB_PASS', 'Rahasia123');
    define('PAYMENT_API_KEY', 'sk_live_9f8e7d6c5b4a3210');
Impact: Anyone with access to the source gets the production DB password and a live payment key.
Quick mitigation: Rotate both secrets now.
Permanent fix: Read secrets from environment variables (`getenv()`) loaded from a non-committed `.env`, with a placeholder `.env.example` (concept, verify for your framework).

**🟠 [HIGH] Debug and display_errors on in production**
Module: security
Location: config.php:4
Evidence:
    define('APP_ENV', 'production');
    define('DEBUG', true);
    ini_set('display_errors', '1');
Impact: With `PDO::ERRMODE_EXCEPTION` (db.php:9), an uncaught PDO error prints the stack trace to the user. A failed connection trace can expose DB connection details, and the SQL injection at orders.php:13 becomes easier to exploit through error output.
Quick mitigation: `ini_set('display_errors', '0')` and `DEBUG` false.
Permanent fix: Per-environment config, `log_errors` on, a global exception handler returning a generic error page (concept, verify for your framework).

**🟠 [HIGH] Email change form has no CSRF token**
Module: security
Location: profile.php:22
Evidence:
    if ($_SERVER['REQUEST_METHOD'] === 'POST') {
        $stmt = db()->prepare('UPDATE users SET email = ? WHERE id = ?');
        $stmt->execute([$_POST['email'], $_SESSION['user_id']]);
    ...
    <form method="post" action="profile.php">
Impact: A third-party page can change a logged-in user's email. If password reset goes by email, this leads to account takeover.
Quick mitigation: Set the session cookie `SameSite=Lax` or `Strict`.
Permanent fix: Per-session CSRF token in a hidden field, checked with `hash_equals` before the UPDATE (concept, verify for your framework).

**🟠 [HIGH] No tests in a project with money and personal data**
Module: test
Location: orders.php:13
Evidence:
    $sql = "SELECT * FROM orders WHERE user_id = $userId AND status LIKE '%" . $q . "%'";
Impact: No `tests/`, `phpunit.xml`, or test files exist. Order listing, invoice access, and email change have no tests, so the IDOR and injection above were not caught.
Quick mitigation: Add an integration test that requests another user's invoice and expects 404.
Permanent fix: PHPUnit with integration tests for the three flows, including access as another user and logged out (concept, verify for your framework).

**🟡 [MEDIUM] Email update has no server-side validation**
Module: security
Location: profile.php:12
Evidence:
    $stmt->execute([$_POST['email'], $_SESSION['user_id']]);
Impact: Empty, missing, or malformed emails are stored. `type="email" required` (profile.php:24) is client-side only.
Quick mitigation: `filter_var($_POST['email'] ?? '', FILTER_VALIDATE_EMAIL)` and reject on failure.
Permanent fix: Validate on the server and show the error next to the field (concept, verify for your framework).

**🟡 [MEDIUM] Session cookie flags not set**
Module: security
Location: orders.php:2
Evidence:
    session_start();
Impact: No `HttpOnly`, `Secure`, or `SameSite` is set in code (same call in profile.php:2 and invoice.php:2). Defaults depend on php.ini, which is not in the repo.
Quick mitigation: Set `session.cookie_httponly`, `session.cookie_secure`, `session.cookie_samesite` in php.ini.
Permanent fix: Call `session_start(['cookie_httponly' => true, 'cookie_secure' => true, 'cookie_samesite' => 'Lax'])` from one shared bootstrap (concept, verify for your framework).

**🟡 [MEDIUM] N+1 product query in order list**
Module: db, performance
Location: orders.php:16
Evidence:
    foreach ($orders as $i => $order) {
        $stmt = db()->prepare('SELECT name, price FROM products WHERE id = ?');
        $stmt->execute([$order['product_id']]);
Impact: One extra query per order. Page time grows linearly with order count.
Quick mitigation: Prepare the statement once outside the loop.
Permanent fix: One query with `JOIN products ON products.id = orders.product_id` (concept, verify for your framework).

**🟡 [MEDIUM] Order list has no pagination and selects every column**
Module: db, performance
Location: orders.php:14
Evidence:
    $orders = db()->query($sql)->fetchAll(PDO::FETCH_ASSOC);
Impact: All orders for the user load at once with `SELECT *`, while the page uses only `product_id` and `total`.
Quick mitigation: Add `LIMIT 50`.
Permanent fix: Paginate with `LIMIT ? OFFSET ?` (or keyset) and select only the needed columns (concept, verify for your framework).

**🟡 [MEDIUM] Redirect to login.php, which does not exist**
Module: system
Location: orders.php:6
Evidence:
    header('Location: login.php');
Impact: Logged-out users land on a 404 (same at profile.php:6). No login flow exists in the repo, so login rate limiting, password hashing, and session regeneration cannot be checked.
Quick mitigation: Confirm whether login lives in another repo.
Permanent fix: Add the login page to the repo or point the redirect at the real one.

**🟡 [MEDIUM] Product lookup result used without a null check**
Module: code
Location: orders.php:29
Evidence:
    <li><?= htmlspecialchars($order['product']['name']) ?> : Rp<?= number_format($order['total']) ?></li>
Impact: If a product was deleted, `fetch()` at orders.php:19 returns `false`, and `$order['product']['name']` gives a warning and `htmlspecialchars(null)` a deprecation. With display_errors on, the warning is shown to users. invoice.php:13 has the same pattern: a missing invoice returns `false` with status 200.
Quick mitigation: `$order['product']['name'] ?? 'Product unavailable'`.
Permanent fix: Use a JOIN that returns the order even with no product, and handle missing rows explicitly. Return 404 from invoice.php when no row exists.

**🟡 [MEDIUM] Order list has no empty state**
Module: ui
Location: orders.php:28
Evidence:
    <?php foreach ($orders as $order): ?>
        <li>...</li>
    <?php endforeach; ?>
Impact: A user with no orders sees an empty list with no message. A DB error shows a raw error (debug on) instead of a friendly message.
Quick mitigation: Add `if (empty($orders))` with "No orders yet".
Permanent fix: Explicit empty and error branches for the view.

**🟡 [MEDIUM] No README or .env.example**
Module: sdlc, docs
Location: config.php:7
Evidence:
    define('DB_HOST', 'localhost');
    define('DB_NAME', 'toko');
Impact: No README, setup steps, schema, or env template exist. A new developer cannot create the database (`orders`, `products`, `invoices`, `users`) or run the app.
Quick mitigation: Add a README with PHP version, DB setup, and run command.
Permanent fix: README, `.env.example` with placeholders, and schema migrations in the repo.

**🔵 [LOW] Business logic, SQL, and HTML in one file**
Module: code
Location: orders.php:13
Evidence:
    $sql = "SELECT * FROM orders WHERE user_id = $userId AND status LIKE '%" . $q . "%'";
Impact: Every page mixes auth check, queries, and rendering (SRP). Auth checks are duplicated in three files (orders.php:5, profile.php:5, invoice.php:5).
Quick mitigation: Move the auth check into one shared include.
Permanent fix: Separate a repository/query layer from the view templates.

**🔵 [LOW] Email form can be submitted twice**
Module: ui
Location: profile.php:25
Evidence:
    <button type="submit">Simpan</button>
Impact: Double clicks send duplicate POSTs. Harmless today (idempotent UPDATE). No success message is shown for `?ok=1` (profile.php:13).
Quick mitigation: Disable the button on submit.
Permanent fix: Disable on submit and show a success notice when `ok=1`.

Not checked
⚪ Login rate limit, password hashing, session regeneration (security 6, 7, 8): login.php is not in the repo.
⚪ HTTPS and HSTS (security 19): no server or proxy config in the repo.
⚪ .env/.git exposure (security 26): no .env, no .gitignore, project is not a git repo. config.php sits in the web root next to the pages; whether it is served is unknown.
⚪ Dependency audit (security 39): no composer.json.
⚪ Backups and restore tests (security 48, infra 14, db 11): no evidence in the repo. Ask the team.
⚪ DB user privileges (security 29, db 12): user is `toko_app` (config.php:9), its grants are not visible.
⚪ Schema constraints, indexes, money column types (db 1, 2, 13): no schema or migrations in the repo.
⚪ Slow query log, request tracing, compression (performance 1, 3, 18): no measurement data or server config. Enable with `SET GLOBAL slow_query_log = 'ON'; SET GLOBAL long_query_time = 0.5;`.
⚪ Payment integration: `PAYMENT_API_KEY` is defined but never used in code. Webhook checks (W1 to W3) not applicable here.
⚪ Privacy items 1, 5, 7: personal data seen: `users.email` (profile.php:11) and invoices (columns unknown). No logging or schema to check masking or encryption.
⚪ Branching, CI, lock file (sdlc 3, 4, 9; test 3): not a git repo, no CI files, no dependency manager.
⚪ Riskiest areas (system 8): no git history.

Fix order
1. Live payment key and DB password hardcoded
2. SQL injection in order search
3. Invoice IDOR: any user can read any invoice
4. Debug and display_errors on in production
5. Email change form has no CSRF token
6. Email update has no server-side validation
7. Session cookie flags not set
8. No tests in a project with money and personal data
9. N+1 product query in order list
10. Order list has no pagination and selects every column
11. Product lookup result used without a null check
12. Redirect to login.php, which does not exist
13. Order list has no empty state
14. No README or .env.example
15. Business logic, SQL, and HTML in one file
16. Email form can be submitted twice
