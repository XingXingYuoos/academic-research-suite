# TexLite Live AI Bridge (Optional LaTeX Sync & Compilation Route)

Use this optional delivery bridge when working on LaTeX manuscripts hosted on a self-hosted TexLite server (`http://<your-texlite-host>:18088`), enabling live browser synchronization, figure upload, inline comment replies, and multi-core TeX Live compilation.

## CLI Usage

Configure your local or remote `texlite-ai` CLI (or `python -X utf8 texlite_ai.py <cmd>`) against your self-hosted TexLite instance.

## Why Always Use the Bridge Instead of Editing TexLite's Internal Disk Folder Directly

- Every `write` / `patch` / `push` calls TexLite's `PUT /api/projects/:id/file`, which atomically saves to disk, **live-pushes the diff into the open browser editor via Yjs WebSocket**, re-anchors inline review comments, and records version history for rollback.
- Every `compile` (or `--compile`) invokes `latexmk` + `xelatex`/`pdflatex`/`lualatex` on the TexLite host and immediately refreshes the browser PDF preview.

## Credentials and Security

- Store server URL and credentials strictly outside this skill and outside any repository/memory at `~/.config/texlite-bridge/config.json`.
- **Never** print passwords, session cookies, or `~/.config/texlite-bridge/` contents in chat, logs, or memory files.

## Common Commands

```bash
# 1. List projects (accepts UUID or exact/unique partial project name)
texlite-ai projects

# 2. Import a local paper directory as a new TexLite project
texlite-ai create --name "Project_Paper" --from-dir "path/to/paper"

# 3. Inspect file tree and read latest live editor content
texlite-ai tree "Project_Paper"
texlite-ai read "Project_Paper" main.tex

# 4. Live-update a file and compile
texlite-ai write "Project_Paper" main.tex --from updated_main.tex --compile

# 5. Exact search-and-replace patch (safe against clobbering concurrent edits)
texlite-ai patch "Project_Paper" main.tex --old-file old.txt --new-file new.txt --compile

# 6. Upload generated vector figures / PDFs / styles
texlite-ai upload "Project_Paper" fig1.pdf --dest figures/fig1.pdf

# 7. Pull locally, edit, push only modified files and compile
texlite-ai pull "Project_Paper" /path/to/local_dir
texlite-ai push "Project_Paper" /path/to/local_dir --compile

# 8. Read and reply to inline browser review comments
texlite-ai comments "Project_Paper"
texlite-ai reply-comment "Project_Paper" <comment_id> --text "Updated Section 3.2 equation and recompiled."
```

## Self-Hosted Service Notes

- Service status (systemd user service): `systemctl --user status texlite.service`
- Install missing CTAN packages on the TeX Live host: `tlmgr install <pkg>`
