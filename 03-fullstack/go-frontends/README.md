# 03-fullstack/go-frontends — a Go server and two front ends, and their images

| Member | Role |
|---|---|
| `.` | A Go server: `/api/hello`, and the `web` build it embeds (`//go:embed all:web/dist`). |
| `web` | A Vite + React SPA that fetches `/api/hello`; one Vitest test. |
| `storefront` | A SvelteKit server (adapter-node) that asks the Go server while it renders (`API_ORIGIN`). |

```sh
jk build                          # both front ends, then the Go program with web's build in it
jk run                            # http://localhost:8080
cd storefront && jk run           # http://localhost:3000, in another terminal
```

## Images

`jk image` needs no Dockerfile and no Docker to build; without `--tarball` or `--registry` it loads the
images into the engine on `PATH`.

```sh
jk image --tag dev                # go-frontends (the SPA inside), storefront, and web: the SPA on nginx

podman network create shop
podman run -d --network shop --name api -p 8080:8080 go-frontends:dev
podman run -d --network shop -p 3000:3000 -e API_ORIGIN=http://api:8080 storefront:dev
podman run -d --network shop -p 8081:8080 web:dev
```

The server that holds the front end is one image; `web` beside it is the other layout, two images. A
front end that ships in a program gets its own image only when its `jk.toml` has an `[image]` table:
here it says where nginx reads `web/nginx/api.conf`, its way to the Go server.
The Java counterpart is `03-fullstack/two-frontends`.
