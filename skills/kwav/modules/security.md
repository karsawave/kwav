# Module: security

## Goal

OWASP Top 10 based security audit. 51 items in 12 groups.

## Tiers

- **Required:** 1, 2, 3, 6, 7, 12, 13, 16, 17, 19, 25, 26, 27, 39, 42, 48.
- **If the feature exists:**
  - Upload: 30 to 33.
  - Public API: 23, 34, 35.
  - Fetching user-supplied URLs: 37.
  - Admin panel: 10, 15.
  - Self-hosting: 46, 47.
  - Webhook/payment: W1 to W3 below.
- **Later:** 20 (strict CSP), 24 (SRI), 28 (key rotation), 38 (encryption at rest), 45 (alerts), 50 (routine scans).
- Other items are checked when the code shows evidence, without forcing them.

## Checklist

### Input & output

1. **Server-side validation.** Input is validated on the server. Client-side validation alone is not enough. Look for controllers using `$_POST`, `$request->input`, `req.body` with no validation rules.
2. **Parameterized queries.** Look for SQL strings concatenated with input: `"SELECT ... " . $_GET`, `` `SELECT ... ${req.query}` ``, `query("..." + x)`, `DB::raw($input)`, `whereRaw("... $x")`. Concatenated user input = 🔴.
3. **Output escaping (XSS).** Look for `echo $_GET`, `echo $row['x']` without `htmlspecialchars`/`esc()`, `{!! !!}`, `v-html`, `dangerouslySetInnerHTML`, `innerHTML =`, `set:html`.
4. **Body size limit.** `post_max_size`, `client_max_body_size`, `bodyParser.json({ limit })`.
5. **No eval/exec/deserialization of external data.** `eval(`, `exec(`, `system(`, `shell_exec`, `unserialize($_`, `pickle.loads`, `new Function(`, `child_process.exec` with user input.

### Authentication

6. **Password hashing.** `password_hash`, bcrypt, argon2. Findings: `md5(`, `sha1(`, `hash('sha256'` for passwords, or plaintext passwords.
7. **Login rate limit and lockout.** The login endpoint has throttling or a failure counter.
8. **Session ID regenerated after login.** `session_regenerate_id(true)`, `$request->session()->regenerate()`.
9. **Tokens expire and can be revoked.** JWT has `exp`, there is a revoke mechanism (denylist, token version, refresh token in DB).
10. **2FA for admins.** (If there is an admin panel.)
11. **Single-use password reset tokens** that expire.

### Authorization

12. **Access check on every endpoint.** Routes that change or read personal data have auth middleware/guards.
13. **Prevent IDOR.** Queries by an ID from the request must include the owner: `WHERE id = ? AND user_id = ?`, a Policy, or a check after fetching. Fetching by `$_GET['id']` with no owner check = 🔴 when the data is personal.
14. **Least privilege.** Default role is the lowest, no `is_admin` settable from the request (mass assignment).
15. **Admin panel restricted.** Role check, ideally an IP allowlist or unguessable path plus 2FA.

### Session & cookies

16. **Cookie flags.** `HttpOnly`, `Secure`, `SameSite` on the session cookie. Check `session.cookie_*`, `cookie: { httpOnly, secure, sameSite }`.
17. **CSRF.** Forms that change data (POST/PUT/DELETE) carry a CSRF token, or the API uses a header token (not a cookie). A `method="post"` form with no token and no global CSRF filter = 🟠, raised to 🔴 for money, password, or delete actions.
18. **Logout destroys the server session.** `session_destroy()`, `invalidate()`, token revoked.

### Transport & headers

19. **HTTPS and HSTS.** HTTP redirects to HTTPS, `Strict-Transport-Security` header. With no server access, put it under "Not checked".
20. **CSP.** `Content-Security-Policy` present, no `unsafe-inline` for scripts where possible.
21. **frame-ancestors** or `X-Frame-Options` (clickjacking).
22. **`X-Content-Type-Options: nosniff`.**
23. **Restricted CORS.** Not `*` with credentials. Look for `Access-Control-Allow-Origin: *`, `cors()` with no options, `origin: true`.
24. **SRI** for third-party CDN scripts and CSS.

### Secrets & config

25. **No hardcoded secrets.** Write the value as `[redacted]` in the evidence. Look for passwords, API keys, tokens, private keys as literals: `password = '...'`, `sk_live_`, `AKIA`, `api_key`, `-----BEGIN`. Production secrets in the repo = 🔴.
26. **`.env` and `.git` not public, `.env` not committed.** Check `.gitignore`, `git ls-files | grep .env`, the web root (`public/`) has no `.env`.
27. **Debug off in production.** `APP_DEBUG=true`, `CI_ENVIRONMENT = development`, `display_errors = On`, `define('DEBUG', true)` in production config = 🟠, raised to 🔴 if it shows credentials or stack traces publicly.
28. **Key rotation.** A documented procedure for rotating secrets.
29. **DB user is not root.** The DB connection does not use `root` or a superuser.

### File upload

30. **Check type from file content**, not the extension or the client's `Content-Type`. `finfo_file`, magic bytes.
31. **Upload size limit.**
32. **Rename and store outside the web root.** Random names, not the user's file name.
33. **Upload folder does not execute scripts.** No PHP handler in the upload folder.

### API & data

34. **API rate limit.**
35. **Responses without sensitive fields.** Password hashes, tokens, internal data not in JSON. Look for `return $user`, `res.json(user)` with no serializer/hidden fields.
36. **Cache does not mix users' data.** Cache keys include the user ID, private responses use `Cache-Control: private`.
37. **Prevent SSRF.** Fetching user-supplied URLs: host allowlist, block private IPs and metadata (169.254.169.254).
38. **Encrypt sensitive data** (national ID, bank account numbers) in the database.

### Webhook & payment (if present)

- **W1. Verify signatures** before processing webhooks.
- **W2. Idempotency.** The same event is not processed twice (store the event ID).
- **W3. Replay protection.** Check timestamps, reject old events.

### Dependencies

39. **Dependency audit.** Run `composer audit` or `npm audit --omit=dev` if dependencies are installed. Otherwise put it under "Not checked" with the command.
40. **Remove unused packages.**
41. **Lock file committed** (`composer.lock`, `package-lock.json`, `pnpm-lock.yaml`, `pubspec.lock` for apps).

### Errors, logs & monitoring

42. **No stack traces in production.** Global error handler, `display_errors` off, generic error responses.
43. **Logs without sensitive data.** Passwords, tokens, national IDs are not logged.
44. **Log important activity.** Login, failed login, permission changes, transactions.
45. **Alerts on suspicious activity.**

### Infra & backup

46 to 49 are checked through `infra.md`. Results are written in the security report with a reference.

46. **Firewall and minimal ports.** (See `infra.md`.)
47. **SSH with keys, root login off.** (See `infra.md`.)
48. **Scheduled backups and restore tests.** (See `infra.md`.) Required. With no evidence in the repo, put it under "Not checked" and ask.
49. **OS and image updates.** (See `infra.md`.)

### Testing

50. **Automated scans before release** (SAST, dependency scans in CI).
51. **Access tests as another user and logged out.** Negative authorization tests exist.

## See also

- Indexes and queries: `db.md`. SQL injection stays in this module.
- Headers via reverse proxy, Docker, firewall: `infra.md`.
- Personal data and log masking: `privacy.md`.
- Authorization tests: `test.md`.
