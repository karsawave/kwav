# Stack: NestJS

## Detection

`@nestjs/core` in `package.json`, a `nest-cli.json` file, `src/main.ts` with `NestFactory.create`.

## Key locations

- Bootstrap: `src/main.ts`
- Modules: `src/**/*.module.ts`
- Controllers: `src/**/*.controller.ts`
- Services: `src/**/*.service.ts`
- DTOs: `src/**/dto/*.ts`
- Guards: `src/**/*.guard.ts`
- Entities/schema: `*.entity.ts`, `prisma/schema.prisma`
- Migrations: `src/migrations/`, `prisma/migrations/`

## Typical findings

- `ValidationPipe` not global, or without `whitelist: true`.
- DTOs with no `class-validator` decorators.
- Controllers with no `@UseGuards` on private routes and no global guard.
- `findOne(id)` from `@Param('id')` with no owner filter.
- `query(\`... ${x}\`)` in TypeORM or Prisma `$queryRawUnsafe`.
- `app.enableCors()` with no options.
- A webhook controller using the parsed JSON body, so the signature cannot be verified.
- Entities returned directly (the `password` field included).
- `HttpService`/axios with no `timeout`.

## Built-in features for permanent fixes

- **Validation:** `app.useGlobalPipes(new ValidationPipe({ whitelist: true, forbidNonWhitelisted: true, transform: true }))`.
- **Auth:** Guards (`AuthGuard('jwt')`), a global guard with a `@Public()` decorator for exceptions.
- **Authorization:** role/policy guards, or CASL.
- **Headers:** `helmet()` in `main.ts`.
- **Rate limiting:** `@nestjs/throttler` (`ThrottlerModule`, `ThrottlerGuard`).
- **Serialization:** `ClassSerializerInterceptor` with `@Exclude()` on sensitive fields.
- **Interceptors:** logging and timeouts (`timeout()` from rxjs).
- **Webhooks:** `rawBody: true` in `NestFactory.create`, verify the signature from `req.rawBody`.
- **Idempotency:** an idempotency key header, store the result per key (table or Redis) before processing.
- **Safe queries:** QueryBuilder with parameters (`:id`), Prisma `$queryRaw` tagged templates.
- **Config:** `@nestjs/config` with env schema validation.
