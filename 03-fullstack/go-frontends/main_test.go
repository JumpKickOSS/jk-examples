package main

import (
	"net/http/httptest"
	"strings"
	"testing"
	"testing/fstest"
)

func TestRoutes(t *testing.T) {
	h := routes(fstest.MapFS{"index.html": {Data: []byte("the page")}, "app.js": {Data: []byte("the script")}})
	for path, want := range map[string]string{
		"/":          "the page",
		"/about":     "the page", // the front end's own route
		"/app.js":    "the script",
		"/api/hello": `{"message":"hello from Go"}`,
	} {
		w := httptest.NewRecorder()
		h.ServeHTTP(w, httptest.NewRequest("GET", path, nil))
		if got := strings.TrimSpace(w.Body.String()); w.Code != 200 || got != want {
			t.Errorf("GET %s: %d %q, want %q", path, w.Code, got, want)
		}
	}
}
