# 03-fullstack/vite-react — a Spring Boot app serving a Vite + React SPA from its image

Generated with `jk new -t java/spring-boot/webapp --frontend vite-react`: the template's Boot app
plus a front end from Vite's own generator (`npm create vite@latest -- --template react-ts`).

| Module | Role |
|--------|------|
| `app` | Spring Boot: `/api/hello`, the SPA from `classpath:/static/`, the SPA fallback, `[java.image]`. |
| `web` | A **node module** (`node = 24`): jk provisions Node.js, runs `npm ci`, the `build` script and the `test` script (Vitest), and puts `dist/` on app's classpath under `static/` because `app` depends on it (`BOOT-INF/classes/static/` in the Boot jar; the Java-only jk packaged it as a `web-0.1.0.jar` resource jar). The page fetches `/api/hello` and shows the greeting. |

```sh
jk build                          # Node.js, the bundle and its Vitest test, the Boot jar, app's tests
jk dev                            # the app, serving the bundle from its build (JumpKick 0.74 does not run Vite's dev server beside it yet)
jk image -m app --tarball target/vite-react-image.tar
```

Known gap: the image is built without the AOT cache `[java.image] aot-cache` asks for (JumpKick 0.74
does not train it yet, and `jk image` warns so).
