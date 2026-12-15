# Demo: a Rocq project for students

Two files: `theories/Defs.v` (definitions) and `theories/Exercises.v`
(exercises, which `Require` the definitions). Nothing needs to be installed
but VS Code, or only a browser: Rocq is downloaded from a *web root*, set in
`.vscode/settings.json`.

## With VS Code on your computer

1. Install [VS Code](https://code.visualstudio.com/) and the VsRocq
   extension.
2. Clone this repository and open its folder (*File → Open Folder*). Trust
   it when asked.
3. Run **Rocq: Compile the project (WebAssembly)** (Ctrl+Shift+P), then open
   `theories/Exercises.v`.

## In the browser, from GitHub

Chrome or Edge; Firefox 122 or Safari 18.2, or later, should
work but were not tested.

1. Open `https://vscode.dev/github/<owner>/<repo>?vscode-coi` (this
   repository, or your fork). Keep `?vscode-coi`: without it Rocq can't be
   interrupted.
2. Install the VsRocq extension (Extensions view) and trust the
   repository.
3. Run **Rocq: Compile the project (WebAssembly)**, then open
   `theories/Exercises.v`. Commit your work from the Source Control view.

## In the browser, from a folder on your computer

Needs Chrome or Edge: Firefox and Safari can't open a local folder in
vscode.dev.

1. Clone or download this repository.
2. Open <https://vscode.dev/?vscode-coi>, *Open Folder*, choose the folder.
3. Install the VsRocq extension, trust the folder, then as above.

## For the teacher

`vsrocq.web.root` in `.vscode/settings.json` points to a root served on this
computer (`python3 web/test/serve.py web/test ~/vsrocq-root` in the
`web` branch of VsRocq). Replace it with the URL of the published root
before giving the repository to the students. See `docs/web/` in that branch.
