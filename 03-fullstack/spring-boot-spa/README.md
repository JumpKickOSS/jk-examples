# 03-fullstack/spring-boot-spa — a JVM backend serving a single-page front end

The most common shape of application people actually ship, as a two-module workspace:

| Module | Role |
|--------|------|
| `app` | Spring Boot: `/api/hello`, the static SPA from `classpath:/static/`, and the SPA fallback. `[java.image]`. |
| `web` | A tiny Vite + React app that fetches `/api/hello`, with one Vitest test. A **node module**: `node = 24` and no JVM sources. |

## The classpath seam

The front end and the back end have two toolchains and one artifact. The seam between them is
a **resource jar**:

1. `web/jk.toml` declares `node = 24`. jk provisions that Node.js, installs from
   `package-lock.json` (`npm ci`) and runs the `build` script, so Vite writes `web/dist/`. Every
   step is cached: a second `jk build` installs and bundles nothing.
2. `app/jk.toml` depends on it with `web.workspace = true`, so jk puts `dist/` on app's classpath
   under `static/`: in the Boot jar it is `BOOT-INF/classes/static/`. Nothing is copied between
   module trees. (The Java-only jk packaged `dist/` as a `web-0.1.0.jar` resource jar in
   `BOOT-INF/lib/`; JumpKick 0.74 lays it below app's classes instead, with the same result at run
   time.)
3. Spring Boot's default static locations already include `classpath:/static/`, so `GET /` and
   `GET /assets/<hash>.js` are served with no configuration. `spa/StaticAssets` adds a one-year
   `Cache-Control` for `/assets/**` only — the file names carry a content hash, `index.html`
   does not and stays uncached.

**The fallback.** A single-page app owns routes the server has never heard of (`/about`).
`spa/SpaFallback` is a `@ControllerAdvice` on `NoResourceFoundException`: a `GET`/`HEAD` outside
`/api`, whose last path segment has no extension, from a client that accepts HTML, gets
`index.html` (`Cache-Control: no-store`) with status 200 — so a deep link and a reload both work.
It deliberately does **not** catch: anything under `/api` (a 404 problem detail, as the API
does), a missing file such as `/missing.png`, or a client that asked for JSON. The bundle's
own assets never reach it.

## Build

```sh
jk build                                      # Node.js, the bundle and its Vitest test, app's Boot jar, the /api/hello test
unzip -l target/app/app-0.1.0-SNAPSHOT.jar | grep static/index.html
java -jar target/app/app-0.1.0-SNAPSHOT.jar   # http://localhost:8080/ and /about and /api/hello
jk guard                                      # spring + monorepo packs
jk image -m app                               # optional: JRE 25 image, the SPA inside, with a trained AOT cache
```

## Two live loops with one command

```sh
jk dev                                        # at the workspace root
```

Nothing in `jk.toml` declares the front end's dev server: `app` depends on the node module `web`,
so the Java-only jk inferred it and ran web's `dev` script under the locked Node.js beside the
app, with the Vite URL (5173) as the front door; Vite serves the React app with hot reload and
proxies `/api` to the JVM on 8080 (`server.proxy` in `vite.config.ts`).

JumpKick 0.74 does not infer it yet: `jk dev` runs the app and serves the bundle from its build
(8080), says so for `web`, and a front-end edit rebuilds the bundle and restarts the app. For
Vite's hot reload meanwhile, declare its dev script in `[dev.sidecars]`.

## What else it shows

- `[java.spring-boot] version` on `app` — one exact Boot pin, and `jk-lock.toml` carries the
  BOM's versions for the whole workspace.
- Root-level test tiers: one `[test.suites.<tag>]` per cost tag beside the built-in `integration` suite, run in every member.
- Guards: the `spring` pack for the framework and the `monorepo` pack for the workspace.
- `[java.build-info]` on `app`: the Boot jar carries `git.properties` and `META-INF/build-info.properties`
  with the commit the build came from.
- The front end is the minimum that shows the seam — no router, state or CSS library.
