# Working in this repository

- `docs/project-instructions.md` and `docs/template-spec.md` are the source of truth. Read them before changing the app or the template, and keep them in step with every change.
- When the template changes, edit `template/src/`, then run `tools/package.sh` so the .imscc, the preview, and the checks stay in sync.
- The app is a single-page browser app with no server and no build step. Load libraries only from cdnjs.cloudflare.com or cdn.jsdelivr.net, pinned to exact versions.
- Never put student data, real faculty names, internal links, or API keys in the repository. The repository is public.
- Canvas page HTML follows the Canvas editor rules in the Template Spec: inline styles only, no scripts or classes (except inline_disabled), no jump links, buttons only on the homepage as images.
- Writing style for anything faculty or students read: plain and direct, few dashes, examples not always in groups of three, adjectives used with intent.
