# Stack: Express

## Detection

`express` in `package.json` dependencies and a file calling `express()`. If `@nestjs/core` is also present, use `nestjs.md` instead.

## Key locations

- Entry: the file in `package.json` `main` or `scripts.start` (often `app.js`, `server.js`, `src/index.ts`)
- Routes: `routes/`, `src/routes/`, `app.get(`/`router.post(` calls
- Middleware: `app.use(` calls, `middleware/`
- Models/DB: `models/`, `db.js`, Prisma, Sequelize, Mongoose, Knex

## Typical findings

- No `helmet()`, or `app.disable('x-powered-by')` missing.
- `cors()` with no options, or `origin: true` with `credentials: true`.
- Routes reading `req.body`/`req.query` with no validation.
- String-built SQL: `` db.query(`... ${req.query.id}`) ``. Mongo queries built from `req.body` objects (operator injection: `{ "$ne": null }`).
- `express-session` with the default MemoryStore in production, no `cookie.secure`/`httpOnly`/`sameSite`.
- An error handler that sends `err.stack` or `err.message` to the client.
- No rate limit on login or public endpoints.
- `express.json()` with no `limit`.
- `res.sendFile`/`path.join` with user input (path traversal).
- Async route handlers with no error handling (unhandled rejections on Express 4).

## Built-in features for permanent fixes

- **Headers:** `helmet()`.
- **CORS:** `cors({ origin: [allowlist], credentials: true })`.
- **Validation:** `zod`, `joi`, or `express-validator` per route.
- **Queries:** parameterized queries (`db.query('... WHERE id = $1', [id])`), ORM query builders; for Mongo, cast input to expected types or use `mongo-sanitize`.
- **Sessions:** a persistent store (Redis, database), `cookie: { secure: true, httpOnly: true, sameSite: 'lax' }`, `app.set('trust proxy', 1)` behind a proxy.
- **Rate limiting:** `express-rate-limit`.
- **Errors:** one final error middleware that logs the error and sends a generic message; Express 5 or a wrapper for async handlers.
- **Body size:** `express.json({ limit: '100kb' })`.
- **Files:** `res.sendFile(name, { root })` with a validated name.
