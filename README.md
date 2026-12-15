# Demo: a Rocq project for students

Two files: `theories/Defs.v` (definitions) and `theories/Exercises.v`
(exercises, which `Require` the definitions). Nothing needs to be installed
but VS Code, or only a browser: Rocq is downloaded from a *web root*, set in
`.vscode/settings.json`.

First, fork this repository on GitHub (*Fork*, at the top of its page):
your work goes to your fork, which you can write to.

## The VsRocq extension

The VsRocq of the Marketplace does not run in the browser yet. Install the
development version published with this project instead:

- **in VS Code on your computer**: download
  [vsrocq.vsix](https://gares.github.io/demo-students-project/vsrocq.vsix),
  then in the Extensions view, *⋯ → Install from VSIX...*, and choose it;
- **in vscode.dev**: vscode.dev only installs extensions from the
  Marketplace, or from `localhost`. Download
  [vsrocq.vsix](https://gares.github.io/demo-students-project/vsrocq.vsix)
  next to `serve-extension.py` (in this repository) and run
  `python3 serve-extension.py`. Then in vscode.dev run **Developer: Install
  Extension From Location...** (Ctrl+Shift+P), give it
  `http://localhost:5000/`, and allow the browser to access the local
  network when asked. Keep `serve-extension.py` running while you use
  vscode.dev: the browser loads the extension from it each time. This
  needs Python: it is a temporary step, until VsRocq is on the Marketplace
  with its browser support.

## With VS Code on your computer

1. Install [VS Code](https://code.visualstudio.com/) and the VsRocq
   extension (see above).
2. Clone your fork and open its folder (*File → Open Folder*). Trust it
   when asked.
3. Run **Rocq: Compile the project (WebAssembly)** (Ctrl+Shift+P), then open
   `theories/Exercises.v`. Commit and push with git.

## In the browser, from GitHub

Chrome or Edge; Firefox 122 or Safari 18.2, or later, should work but were
not tested.

1. Open `https://vscode.dev/github/<you>/<repo>?vscode-coi`, where
   `<you>/<repo>` is your fork. Sign in to GitHub. Keep `?vscode-coi`:
   without it Rocq can't be interrupted.
2. Install the VsRocq extension (see above) and trust the repository.
3. Run **Rocq: Compile the project (WebAssembly)**, then open
   `theories/Exercises.v`.
4. Commit from the Source Control view: the commit goes directly to your
   fork. Until you commit, your changes are only in this browser.

## In the browser, from a folder on your computer

Needs Chrome or Edge: Firefox and Safari can't open a local folder in
vscode.dev.

1. Clone your fork (or download it).
2. Open <https://vscode.dev/?vscode-coi>, *Open Folder*, choose the folder.
3. Install the VsRocq extension (see above), trust the folder, then as
   above.

## For the teacher

`vsrocq.web.root` in `.vscode/settings.json` points to the web root that
`.github/workflows/web-root.yml` publishes on the GitHub Pages of this
repository: Rocq's Corelib, the language server and `rocq c`/`rocq dep`
compiled to WebAssembly; and the VsRocq extension of the same branch
(`vsrocq.vsix`). Run it from the Actions tab (*Publish the web
root*) to rebuild it; *Settings → Pages → Source* must be *GitHub Actions*.

To try a root on your computer instead, set `vsrocq.web.root` to
`http://127.0.0.1:8001/` and serve it with
`python3 web/test/serve.py web/test ~/vsrocq-root` in the `web` branch of
VsRocq. See `docs/web/` in that branch.
