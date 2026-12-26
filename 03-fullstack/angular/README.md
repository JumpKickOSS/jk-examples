# 03-fullstack/angular — an Angular single-page app as a node module

Generated with `jk new --lang node -t angular` (`@angular/cli new`). jk infers the framework from
`angular.json`: it builds with `ng build` into `dist/angular/browser/` and runs `ng test`
(Vitest on jsdom, no browser) as the module's test step.

```sh
jk build                          # Node.js from the lock, npm ci, ng build, ng test
jk image --tarball target/angular.tar   # nginx serving dist/, port 8080
```

`jk dev` has no program to run here: JumpKick 0.74 does not start a front end's own dev server yet,
so use `npx ng serve` for hot reload.

`jk image` needs no setting: a front end no other member ships gets an nginx image that runs as a user
other than root and answers `index.html` for the client-side router's paths. In a workspace whose
backend depends on it, the build ships inside the backend instead.
