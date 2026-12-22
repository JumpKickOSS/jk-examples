# 03-fullstack/two-frontends — one API, two front ends, one `jk dev`

| Module | Role |
|--------|------|
| `app` | Spring Boot API (`/api/hello`); serves `admin` from `classpath:/static/`. |
| `admin` | Vite + React admin SPA, a node module `app` depends on (its bundle on app's classpath under `static/`). Fetches `/api/hello` (Vite proxies `/api` to :8080); one Vitest test. |
| `storefront` | Next.js storefront, a standalone node server of its own. Fetches `/api/hello`, which a `rewrites()` in `next.config.ts` sends to the app (`API_ORIGIN`, default `http://localhost:8080`); one Vitest test. |

Generated with `jk new -t java/spring-boot/webapp --frontend vite-react` (its `web` renamed
`admin`) and `jk new --lang node -t next storefront` inside the workspace, which joins it.

```sh
jk build                          # every module; app's JUnit and both front ends' Vitest tests
jk dev -m app                     # the API on 8080, serving admin's bundle from its build
cd storefront && jk run           # the standalone storefront server on 3000
```

No `[dev.sidecars]` is written. The Java-only jk's root `jk dev` inferred each node module's dev
server (admin's Vite on 5173, storefront on 3000) beside the app and printed one ready line listing
both front doors. JumpKick 0.74 does not infer front-end dev servers yet and runs one program per
session: `jk dev -m app` runs the app (serving admin's bundle from its build, rebuilt and restarted on an
edit), and a front end's own dev server is declared in `[dev.sidecars]` to run beside it.
