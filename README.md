# TAMU Course Builder 2.0

A browser-based app that takes a faculty member from course concept to a complete Canvas course export package (.imscc), plus a backup file set that can rebuild the course by hand. It is built for faculty in any college or school at Texas A&M.

The app collects course information, drafts an aligned course map with the TAMU AI Chat API, revises the map with the faculty member until they approve it, and builds the course from a standard template. Later stages review existing course exports and help update pages in a live course.

## Status

| Stage | What it does | Status |
|---|---|---|
| 1. Course information | Intake form, syllabus pre-fill, banner image, saving | First build |
| 2. Course map | AI-drafted outcomes, modules, activities, schedule, rubrics, story, AI practice plan | Next |
| 3. Review and approve | Comments, revisions, version history, approval | Planned |
| 4. Build the course | .imscc package and course file set | Planned |
| 6. Update a live page | Paste-ready HTML for Canvas | Planned |
| 5. Review an existing course | Findings, fixes, tabbed-content conversion | Planned |

## How it works

- Runs entirely in the browser. There is no server.
- Each faculty member uses their own TAMU AI Chat API key. The key goes only to the TAMU AI Chat API and is kept for the session unless the user chooses to remember it on their computer.
- Work is saved in the browser, and users can save and open a project file on their computer.
- No student data is collected or used.

## Try it

1. Download or clone the repository.
2. Open `api-test.html` in a browser and run the three tests with a TAMU AI Chat API key. This confirms the API can be called from a web page.
3. Open `index.html` to use the app.

If a test is blocked when the file is opened directly, serve the folder locally instead: run `python -m http.server 8000` in the repository folder, then open `http://localhost:8000/`.

## Repository layout

| Path | Contents |
|---|---|
| `index.html` | The app |
| `api-test.html` | Checks whether the TAMU AI Chat API can be called from the browser |
| `template/Course-Template-TAMU.imscc` | The reference course template, ready to import into Canvas |
| `template/src/` | The template unpacked, so changes can be reviewed file by file |
| `preview/` | A Canvas-style preview of the template, generated from the package |
| `docs/project-instructions.md` | What the app does, stage by stage (source of truth) |
| `docs/template-spec.md` | How every course the app builds is structured (source of truth) |
| `tools/` | Scripts to repackage the template, regenerate the preview, make button images, and check a package |
| `tests/` | Browser tests for the app. They use a simulated TAMU AI Chat, so no key is needed. Run `python3 tests/intake_validation.py` or `python3 tests/course_map.py` (needs Playwright for Python). |

## Changing the template

1. Edit files in `template/src/`.
2. Run `tools/package.sh`. It rebuilds the .imscc, regenerates the preview, and runs the package checks.
3. Update `docs/template-spec.md` if the change affects structure or rules.

## Before release

The checks listed under "Sandbox checks before release" in `docs/project-instructions.md` must pass in a Texas A&M Canvas sandbox with a student test account.
