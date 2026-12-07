kwav · Karsa Wave Audit · all · test-project
kwav version: 1.1.0 · Date: 2026-12-07 · Mode: full
Detected stack: PHP (plain, no framework), server-rendered web app with a JSON endpoint. No stack file matched: permanent fixes are "concept, verify for your framework".
Skipped modules: seo: every page is behind login (orders.php:5, profile.php:5, invoice.php:5), so nothing is indexable. infra: no Dockerfile, compose, proxy config, or deploy scripts in the repo.

Component map
- Backend pages: orders.php, profile.php (PHP, server-rendered HTML)
- JSON endpoint: invoice.php (PHP)
- Database access: db.php (PDO, MySQL)
- Config: config.php (PHP constants)

Data flows
1. Order list: orders.php > db.php > orders, products
2. Profile email update: profile.php (POST) > db.php > users
3. Invoice fetch: invoice.php?id= > db.php > invoices

External integrations
- Payment API: key defined at config.php:11, no call site found in the repo. timeout: not applicable, on failure: not applicable

Risky features: upload no, public API no (invoice.php is session-only JSON), admin no, URL fetch no, payment yes (key only, no code), self-host unknown

Status per module
| Module | Status | 🔴 | 🟠 | 🟡 | 🔵 |
|---|---|---|---|---|---|
| system | has findings | 0 | 0 | 1 | 0 |
| security | has findings | 3 | 2 | 3 | 0 |
| performance | has findings | 0 | 0 | 2 | 0 |
| code | has findings | 0 | 0 | 1 | 1 |
| test | has findings | 0 | 1 | 0 | 0 |
| db | has findings | 1 | 0 | 3 | 0 |
| ui | has findings | 0 | 0 | 1 | 1 |
| seo | ⚪ skipped | 0 | 0 | 0 | 0 |
| infra | ⚪ skipped | 0 | 0 | 0 | 0 |
| sdlc | has findings | 0 | 0 | 1 | 0 |
| privacy | has findings | 1 | 0 | 0 | 0 |
| docs | has findings | 0 | 0 | 1 | 0 |

Summary: 🔴 3 · 🟠 3 · 🟡 9 · 🔵 2

**🔴 [CRITICAL] SEC-2 SQL injection in order search**
Module: security, db
Location: orders.php:13
Evidence:
    $q = $_GET['q'] ?? '';

    $sql = "SELECT * FROM orders WHERE user_id = $userId AND status LIKE '%" . $q . "%'";
    $orders = db()->query($sql)->fetchAll(PDO::FETCH_ASSOC);
Impact: Any logged-in user can read or change any table through `q`, including other users' orders and the users table.
Quick mitigation: Reject `q` values that are not in a fixed list of status values.
Permanent fix: Use a prepared statement: `prepare("... AND status LIKE ?")` and `execute([$userId, '%' . $q . '%'])`.

**🔴 [CRITICAL] SEC-13 IDOR on invoice endpoint**
Module: security, privacy
Location: invoice.php:11
Evidence:
    $id = (int) ($_GET['id'] ?? 0);
    $stmt = db()->prepare('SELECT * FROM invoices WHERE id = ?');
    $stmt->execute([$id]);
Impact: Any logged-in user can read every invoice by counting `id` upward.
Quick mitigation: Add `AND user_id = ?` bound to `$_SESSION['user_id']`.
Permanent fix: Always scope the query by owner (`WHERE id = ? AND user_id = ?`) and return 404 when no row matches. Concept, verify for your framework.

**🔴 [CRITICAL] SEC-25 Production DB password and live payment key hardcoded**
Module: security
Location: config.php:10
Evidence:
    define('DB_PASS', 'Rahasia123');
    define('PAYMENT_API_KEY', 'sk_live_9f8e7d6c5b4a3210');
Impact: Anyone with repo access holds the production database password and a live payment key.
Quick mitigation: Rotate the DB password and the payment key now.
Permanent fix: Read secrets from environment variables (`getenv('DB_PASS')`), keep an `.env.example` with placeholders, and keep `.env` out of the repo.

**🟠 [HIGH] SEC-27 Debug and display_errors on in production config**
Module: security
Location: config.php:4
Evidence:
    define('APP_ENV', 'production');
    define('DEBUG', true);
    ini_set('display_errors', '1');
Impact: With `PDO::ERRMODE_EXCEPTION` (db.php:9) and no handler, an uncaught DB error prints the message and stack trace to the user (also SEC-42).
Quick mitigation: Set `display_errors` to `0` and `DEBUG` to `false`.
Permanent fix: Drive both from the environment, log errors with `log_errors`, and return a generic error page.

**🟠 [HIGH] SEC-17 Email change form has no CSRF token**
Module: security
Location: profile.php:22
Evidence:
    <form method="post" action="profile.php">
        <label for="email">Email</label>
        <input id="email" name="email" type="email" required>
Impact: Another site can submit this form for a logged-in user and change their email, which can lead to account takeover through password reset.
Quick mitigation: Set the session cookie to `SameSite=Lax`.
Permanent fix: Generate a per-session token, put it in a hidden field, and check it with `hash_equals` before the UPDATE at profile.php:11.

**🟠 [HIGH] TEST-1 No tests in a project with personal and money data**
Module: test
Location: (project root): no tests/, phpunit.xml, or *Test.php
Evidence:
    config.php  db.php  invoice.php  orders.php  profile.php
Impact: The IDOR and injection bugs above would not be caught by any check. Order, invoice, and profile flows have no coverage.
Quick mitigation: Add one test per flow that requests another user's invoice and expects a denial.
Permanent fix: Add PHPUnit with integration tests for orders, invoice, and profile, including logged-out and other-user cases.

**🟡 [MEDIUM] SEC-1 Email not validated on the server**
Module: security
Location: profile.php:12
Evidence:
    $stmt->execute([$_POST['email'], $_SESSION['user_id']]);
Impact: Any string, including empty, is saved as the user's email. `type="email"` only checks in the browser.
Quick mitigation: Reject the request when `filter_var($_POST['email'] ?? '', FILTER_VALIDATE_EMAIL)` is false.
Permanent fix: Validate all POST input on the server before writing, and show the error next to the field.

**🟡 [MEDIUM] SEC-16 Session cookie flags not set**
Module: security
Location: orders.php:2
Evidence:
    session_start();
Impact: The session cookie uses php.ini defaults, which often lack `Secure`, `HttpOnly`, and `SameSite`. Same call in profile.php:2 and invoice.php:2.
Quick mitigation: Set `session.cookie_secure`, `session.cookie_httponly`, and `session.cookie_samesite=Lax` in php.ini.
Permanent fix: Call `session_set_cookie_params([...])` in one shared bootstrap before `session_start()`.

**🟡 [MEDIUM] DB-3 N+1 query for products in order list**
Module: db, performance
Location: orders.php:16
Evidence:
    foreach ($orders as $i => $order) {
        $stmt = db()->prepare('SELECT name, price FROM products WHERE id = ?');
        $stmt->execute([$order['product_id']]);
Impact: One extra query per order. The page slows as order count grows.
Quick mitigation: Prepare the statement once outside the loop.
Permanent fix: Load orders and products in one query with `JOIN products ON products.id = orders.product_id`.

**🟡 [MEDIUM] DB-5 Order list has no LIMIT or pagination**
Module: db, performance
Location: orders.php:13
Evidence:
    $sql = "SELECT * FROM orders WHERE user_id = $userId AND status LIKE '%" . $q . "%'";
Impact: A user with many orders loads all of them, plus one product query each (DB-3). Also PERF-20.
Quick mitigation: Add `LIMIT 50`.
Permanent fix: Add page-based or cursor pagination with `LIMIT ? OFFSET ?`.

**🟡 [MEDIUM] DB-4 SELECT * returned straight to the client**
Module: db, security
Location: invoice.php:11
Evidence:
    $stmt = db()->prepare('SELECT * FROM invoices WHERE id = ?');
    ...
    echo json_encode($invoice);
Impact: Every invoice column, including internal ones, is sent in the JSON response (SEC-35).
Quick mitigation: List only the columns the client needs.
Permanent fix: Select named columns and map them to a response array.

**🟡 [MEDIUM] CODE-1 Missing product row breaks the order list**
Module: code
Location: orders.php:29
Evidence:
    <li><?= htmlspecialchars($order['product']['name']) ?> : Rp<?= number_format($order['total']) ?></li>
Impact: If a product was deleted, `fetch()` at orders.php:19 returns false, and the page raises warnings and `htmlspecialchars(null)` deprecations. invoice.php:16 similarly returns `false` with status 200 for a missing invoice.
Quick mitigation: Use `$order['product']['name'] ?? 'Product unavailable'`.
Permanent fix: Use a JOIN (DB-3) with a fallback name, and return 404 from invoice.php when no row is found.

**🟡 [MEDIUM] UI-1 Order list has no empty or error state**
Module: ui
Location: orders.php:28
Evidence:
    <ul>
    <?php foreach ($orders as $order): ?>
Impact: A user with no orders, or a search with no match, sees an empty page with only a heading.
Quick mitigation: Add `if (empty($orders))` with a "No orders yet" message.
Permanent fix: Render empty and error states, and catch DB errors with a friendly message.

**🟡 [MEDIUM] SDLC-1 No README or setup instructions**
Module: sdlc, docs
Location: (project root): README.md missing
Evidence:
    config.php  db.php  invoice.php  orders.php  profile.php
Impact: No one can tell the PHP version, DB schema, or how to run the app. Also DOCS-1, DOCS-2.
Quick mitigation: Write a README with PHP version, DB setup, and run command.
Permanent fix: Add README, `.env.example` (SDLC-2), and a schema file.

**🟡 [MEDIUM] SYS-X Redirect target login.php does not exist**
Module: system
Location: orders.php:6
Evidence:
    header('Location: login.php');
Impact: Logged-out users are sent to a 404. Same in profile.php:6. The login flow cannot be audited.
Quick mitigation: Add login.php or point the redirect at the real login page.
Permanent fix: Keep the login page in the repo so auth can be reviewed and tested.

**🔵 [LOW] CODE-7 Page scripts mix SQL, logic, and HTML**
Module: code
Location: orders.php:13
Evidence:
    $sql = "SELECT * FROM orders WHERE user_id = $userId AND status LIKE '%" . $q . "%'";
    ...
    <?php foreach ($orders as $order): ?>
Impact: Queries cannot be reused or tested apart from the page.
Quick mitigation: Move the order query into a function in a separate file.
Permanent fix: Split into a repository function and a template. Concept, verify for your framework.

**🔵 [LOW] UI-4 Profile form can be submitted twice**
Module: ui
Location: profile.php:25
Evidence:
    <button type="submit">Simpan</button>
Impact: A double click sends two updates. Low harm because the UPDATE is idempotent. The `ok=1` result at profile.php:13 is also never shown (UI-14).
Quick mitigation: Disable the button on submit.
Permanent fix: Disable on submit and show a success message when `ok=1` is present.

Not checked
⚪ SEC-6, SEC-7, SEC-8 password hashing, login rate limit, session regeneration: login.php is not in the repo.
⚪ SEC-19 HTTPS and HSTS: no server config in the repo.
⚪ SEC-39 dependency audit: no composer.json.
⚪ SEC-48 / INFRA-14 backups and restore tests: no evidence in the repo. Ask the team.
⚪ SEC-W1 to W3 payment webhooks: payment key exists (config.php:11) but no payment code in the repo.
⚪ PERF-1, PERF-3 slow query log and request tracing: no measurement data. Run `SET GLOBAL slow_query_log = 'ON'; SET GLOBAL long_query_time = 0.5;`.
⚪ DB-1, DB-2 schema constraints and indexes: no schema or migrations in the repo.
⚪ PRIV-1, PRIV-7 personal data inventory and encryption: no schema. users.email and invoices are personal data.
⚪ SDLC-3 branching: not a git repo.
⚪ UI-8 keyboard focus: no CSS in the repo, needs the rendered view.

Fix order
1. SEC-25 Production DB password and live payment key hardcoded
2. SEC-2 SQL injection in order search
3. SEC-13 IDOR on invoice endpoint
4. SEC-27 Debug and display_errors on in production config
5. SEC-17 Email change form has no CSRF token
6. SEC-1 Email not validated on the server
7. SEC-16 Session cookie flags not set
8. DB-3 N+1 query for products in order list
9. DB-5 Order list has no LIMIT or pagination
10. DB-4 SELECT * returned straight to the client
11. CODE-1 Missing product row breaks the order list
12. SYS-X Redirect target login.php does not exist
13. TEST-1 No tests in a project with personal and money data
14. UI-1 Order list has no empty or error state
15. SDLC-1 No README or setup instructions
16. UI-4 Profile form can be submitted twice
17. CODE-7 Page scripts mix SQL, logic, and HTML
