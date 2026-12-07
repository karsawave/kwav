# Stack: Go (web services)

## Detection

A `go.mod` file. Check it for the HTTP framework: `net/http` only, `github.com/gin-gonic/gin`, `github.com/labstack/echo`, `github.com/go-chi/chi`, or `github.com/gofiber/fiber`.

## Key locations

- Entry: `main.go`, `cmd/<name>/main.go`
- Handlers and routes: `internal/`, `handlers/`, `routes/`, `api/`
- DB: `database/sql`, `sqlx`, `gorm`, `pgx`; migrations in `migrations/`
- Config: env reads (`os.Getenv`), config structs

## Typical findings

- `http.ListenAndServe` with a default `http.Server` (no `ReadTimeout`, `WriteTimeout`, `IdleTimeout`).
- `http.Get`/`http.DefaultClient` for outbound calls (no timeout).
- `fmt.Sprintf` building SQL with input, `db.Raw`/`Exec` with concatenated strings in GORM.
- Errors ignored with `_` on DB or IO calls.
- `err.Error()` sent to the client.
- Goroutines started per request with no context or limit.
- `rows` not closed (`defer rows.Close()` missing), connection leaks.
- No `MaxBytesReader` on request bodies.
- Shared maps written from several goroutines with no mutex.
- `html/template` replaced by `text/template` for HTML output (no escaping).

## Built-in features for permanent fixes

- **Server timeouts:** `&http.Server{ReadTimeout: ..., WriteTimeout: ..., IdleTimeout: ...}`.
- **Client timeouts:** `&http.Client{Timeout: 10 * time.Second}` and `http.NewRequestWithContext`.
- **Queries:** placeholders (`db.QueryContext(ctx, "... WHERE id = $1", id)`), GORM with `?` placeholders.
- **Body size:** `http.MaxBytesReader`.
- **Context:** pass `r.Context()` down to DB and HTTP calls.
- **Escaping:** `html/template`.
- **Concurrency:** `sync.Mutex`/`sync.Map`, `errgroup` with a limit, run tests with `go test -race`.
- **Errors:** log the error, send a generic message; wrap with `fmt.Errorf("...: %w", err)`.
- **Framework middleware:** gin `Recovery`, echo `middleware.Secure`/`RateLimiter`, chi `middleware.Timeout`/`Throttle`.
- **Static checks:** `go vet`, `govulncheck` (read-only; run only if the toolchain is installed).
