# Module: infra

## Goal

Docker, docker-compose, reverse proxy, server, backup, and basic monitoring.

## Relevance

Check for: `Dockerfile`, `docker-compose*.yml`, `compose*.yaml`, `nginx.conf`, `*.conf` in deploy folders, `Caddyfile`, `.htaccess`, `ansible/`, `terraform/`, deploy scripts. Server items (firewall, SSH, OS updates) are usually not visible in the repo. With no evidence, put them under "Not checked" and ask the user. Never invent server state.

## Tiers

- **Required:** 1, 3 (if there is a Dockerfile), 7, 9 (if there is a compose file), 14 (backup).
- **If the feature exists (self-hosting):** 10 to 13.
- **Later:** 2, 4, 5, 6, 8, 15.

## Checklist

### Dockerfile

1. **Not running as root.** A `USER <non-root>` line.
2. **Slim image.** `-slim`/`-alpine`/distroless base, multi-stage build, no build tools in the final image.
3. **No secrets in the image.** No `ENV PASSWORD=`, `COPY .env`, or leftover `ARG TOKEN` in layers.
4. **`.dockerignore`** excludes `.git`, `.env`, `node_modules`.
5. **Healthcheck** (`HEALTHCHECK` or `healthcheck:` in compose).
6. **Pinned version tags**, not `latest`.

### docker-compose

7. **Secrets via env files or secrets**, not literals in YAML.
8. **Network.** The database does not expose a host port (`ports: "3306:3306"`) unless needed; use an internal network.
9. **Restart policy and volumes** for persistent data (the database survives container recreation).

### Reverse proxy & server

10. **Security headers** at the proxy: HSTS, `X-Content-Type-Options`, `frame-ancestors`/`X-Frame-Options`, `server_tokens off`. (Reported back to `security.md` 19 to 22.)
11. **Firewall and minimal ports** (security 46). Only 80, 443, and SSH.
12. **SSH with keys, root login off** (security 47). `PermitRootLogin no`, `PasswordAuthentication no`.
13. **OS and image updates** (security 49). Unattended upgrades or scheduled image rebuilds.

### Backup & monitoring

14. **Scheduled backups and restore tests** (security 48). Look for backup scripts, cron, backup services. No evidence of a restore test = 🟠 when there is production data.
15. **Basic monitoring.** Uptime checks, disk, memory, centralized logs.

## See also

- App headers and cookies: `security.md`.
- Backup before migrations: `db.md`.
- Deploy and rollback: `sdlc.md`.
