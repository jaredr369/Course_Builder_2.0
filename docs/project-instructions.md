# Course Builder: Project Instructions

## Purpose
Build an application that takes a faculty member from course concept to a complete, importable Canvas course export package (.imscc) quickly and on their own. The app collects course information, generates an aligned course map, revises the map with the faculty member until they approve it, and builds the course from the standard course template. Alongside the package, it produces a course file set that anyone can use to rebuild the course by hand. The app can also review an existing Canvas course export and return an improved package, and it helps faculty update individual pages in a course that is already live.

## Users
The primary user is a faculty member working alone. Treat faculty as experts in their field, not in instructional design, accessibility, or Canvas. The app supplies that expertise: it drafts as much as possible, explains its choices in a sentence or two, and builds accessibility and good design in by default. Instructional designers may use the app or support a faculty member, but no step requires them.

The app follows the course development process of one instructional design team, but it is meant for faculty in any college or school at Texas A&M. Outputs use neutral, university-level formats and wording rather than one unit's templates or terms.

## Modes
1. Build a new course (Stages 1 to 4)
2. Review an existing course before it is in use (Stage 5)
3. Update a page in a live course (Stage 6)

Every mode also produces or updates the course file set (see Course file set).

## Build approach
- Form: a web app that runs entirely in the faculty member's browser. Each faculty member enters their own TAMU AI Chat API key, and the app calls the TAMU AI Chat API with it. The key is kept only for the session unless the faculty member chooses to remember it on their own computer.
- Saving work: the app saves progress in the browser and lets the faculty member save and open a project file on their own computer. No server stores courses or keys.
- Build order: Stages 1 to 4 with the course file set first, then Stage 6, then Stage 5.
- Owner: Jared maintains the app and runs its testing. Permissions are requested from university IT or other offices if the build turns out to need them (for example, a server if the API cannot be called from the browser).
- Cost: faculty use their own TAMU AI Chat allowance; the app does not limit or track usage.

## Stage 1: Intake
Required:
1. Course prefix, number, title, and credit hours. The course number sets the Bloom's level.
2. Catalog description, verbatim.
3. University-approved course learning outcomes: ask whether the course has them.
   - If yes, the faculty member enters them verbatim.
   - If the faculty member is not sure, the app tells them they can find out from their instructional designer, program director, or department chair, and lets them save intake and come back once they know.
   - If no, the faculty member confirms that the course has none, and the app records "None on file" and continues. Some programs do not have university-level course outcomes.
4. Program learning outcomes the course supports.
5. Faculty vision: the knowledge and skills students should leave with.
6. Number of modules.
7. Course start and end dates, plus any breaks.
8. Module open day and time. Default: 12:00 a.m. CT on the first day of the module week.
9. Typical due day and time. Default: Sunday at 11:59 p.m. CT. For discussions, also the initial post day. If the last module's usual due date would fall after the course end date (for example, a Sunday due date when the course ends on a Friday), intake says so, and the faculty member either moves the last due date to the end date or changes the dates or the number of modules.
10. Delivery format (online asynchronous, online with live sessions, hybrid, or face-to-face), the live session schedule, if any, and whether students are required to attend. Required session time counts toward student workload; optional sessions do not.
11. Instructor information: name, title, email, office hours, and a short bio.
12. For a course that has been taught before: last semester's syllabus exported from Simple Syllabus (PDF or Word). Pre-fill every intake answer the syllabus contains and ask only for what is missing. A brand-new course skips this item. If the syllabus lists course learning outcomes, the app shows them and asks the faculty member to confirm whether they are the university-approved outcomes.

Optional:
13. Required texts, software, and materials the faculty member already has.
14. Preferred activity types and sources the faculty member wants to use.
15. A banner image for the course: one wide image, at least 1224 pixels wide, with no text in it. The faculty member confirms they have the rights to use it and, unless it is their own photo, gives its TASL details (Title, Author, Source, License). The app crops it into the home and page banners and builds the course card. With no upload, the app uses the template's default images. See Banner images and Image attribution in the Template Spec.
16. Course story preferences: a kind of organization or industry the faculty member would like the story set in, any characters or situations they already use, or a choice to leave the story out. Before accepting a no, the app explains in a sentence why a course story is strongly suggested.
17. AI practice preferences: whether the faculty member wants NotebookLM study notebooks, practice notebooks, both, or neither. The app suggests which modules each fits (study notebooks for reading-heavy modules, practice notebooks for modules at Apply or higher) and notes that each notebook is something the faculty member will create and maintain.

Validate as you go: the modules must fit between the start and end dates, and required items must be complete before Stage 2. When the faculty member tries to continue with problems, the app lists them at the top of the page and highlights each question that needs fixing, with a message under it that starts with "Fix:". Selecting an item in the list moves to that question. Each highlight clears as soon as the question is fixed. Item 3 is complete when the outcomes are entered or the faculty member confirms there are none.

## Stage 2: Course map
The app generates items 4 through 16. The faculty member reviews and edits; they should not have to write these from scratch.

1. Catalog description (verbatim)
2. Approved course learning outcomes (verbatim, never edited), or "None on file" when the course has none
3. Faculty vision (verbatim)
4. Detailed Course Outcomes: robust, measurable outcomes that follow best practices for writing course learning outcomes. Keep them between 3 and 6; the app flags any count outside that range. University-approved outcomes are never flagged, however many there are, because faculty cannot change them.
   - When the course has university-approved outcomes: the Detailed Course Outcomes align with the approved outcomes, the program outcomes, and the vision, but are far more specific. Each one maps to at least one approved outcome, and together they cover every approved outcome.
   - When it has none: the Detailed Course Outcomes are built from the program outcomes, the catalog description, and the vision. They serve as the course's outcomes, and the app notes in the map that no university-approved outcomes were on file so reviewers know why.
5. Module titles with a short overview for each module
6. Module objectives: 3 to 4 measurable objectives per module, each mapped to a Detailed Course Outcome
7. Learning activities, with type, title, short description, points, assignment group, due date, and individual or group format for each. Each module has 2 to 4 activities, or 5 when the activities are short. Time decides the number: a module with heavy reading has fewer activities. Ungraded practice counts as an activity.
8. Alignment matrix: approved outcome (when there are any) to Detailed Course Outcome to module objective to activity, with the activity's Bloom's level and, when the course has a story, the module's story situation. Without approved outcomes, the matrix starts at the program outcome and the Detailed Course Outcome.
9. Grading plan: assignment groups and weights that total 100%
10. Week-by-week schedule with real dates for module openings, live sessions, and every due date
11. Suggested learning materials for each module, marked Required or Supplementary. The app describes what to look for; the faculty member chooses the actual materials (see the materials rules below).
12. Materials to create: one row per item with module, type (video, audio, text, slides, dataset, interactive reading, instructor-authored reading, or scenario run-through), working title, purpose, and target length
13. Estimated student workload per module, checked against the target of about 12 hours (see How the app drafts the map)
14. A draft Canvas rubric for each graded activity, with criteria and four rating levels whose points total the activity's points
15. Course story (strongly suggested, drafted by default unless the faculty member chose to leave it out): a fictional organization, one to three fictional protagonists, and for each module a setting within the organization and an obstacle tied to that module's objectives, building toward a final challenge that lines up with the major project. See Course story in the Template Spec.
16. AI practice plan, for the modules the faculty member chose:
    - Study notebook: the sources to add (only ones the faculty member has the rights to share), the study aids to create, and suggested student questions.
    - Practice notebook: practice instructions with two to four cases tied to the module objectives and the story, listed from lower to higher Bloom's level, plus a student backup prompt.
    See AI practice in the Template Spec.

How the app drafts the map:
- The app drafts the map in parts so that long courses fit within TAMU AI Chat's reply limits. The first part covers the Detailed Course Outcomes, module titles and overviews, assignment groups, and major project. The second covers the module objectives and the course story. Each later part covers one module: activities, rubrics, material suggestions, materials to create, and AI practice. Each later part sees the activities already planned, so it can vary them.
- When TAMU AI Chat includes token counts with its replies, the app adds them up and shows the total while drafting and on the finished map. The app cannot show the faculty member's remaining allowance unless TAMU AI Chat reports it.
- The app asks TAMU AI Chat to stream each reply, so text arrives while it is written and the connection does not time out on long replies. The page shows how much text has arrived. If streaming is not accepted, the app asks for the whole reply at once instead. A long request is sent only to the address that already worked, never repeated at the other address.
- Each finished part is saved in the browser. If drafting stops, the faculty member can try again from where it stopped.
- After each part is drafted, the app checks it against the targets it can measure. When the Detailed Course Outcomes fall outside 3 to 6, or a module misses its workload, its number of activities, its rubric totals, an unassessed objective, or variety (the same set of activity types as most earlier modules), the app sends that part back to TAMU AI Chat once with the specific problems. It keeps the revision only if it has fewer problems. Anything still unresolved is listed in the checks on the map.
- The app works out the schedule, due dates, alignment matrix, grading totals, and workload itself, so these are exact rather than written by the AI. Breaks are read from the dates in each break line.
- The app adds the Getting Started items (Discussion | Class Introductions and Quiz | Syllabus Acknowledgement) to the Getting Started group.
- The workload target is about 12 hours of student engagement per module. Everything counts toward it: reading, viewing, studying, preparation, activities, and required live session time. Optional live sessions do not count. Times are estimated for a typical student, the majority in the middle; some students will need more time and some less. The AI is asked to plan within 11 to 13 hours, and the app marks any module outside that range.
- The map shows a plain reminder, not a check, that materials are suggestions to choose and confirm. The checks at the top of the map confirm that the weights total 100%, that every approved outcome is covered, that every Detailed Course Outcome is assessed, that there are 3 to 6 Detailed Course Outcomes, that each module has 3 or 4 objectives and 2 to 5 activities, that each objective is assessed, that rubrics total their activity's points, activity variety, workload, and that the schedule fits. Only problems that need attention are marked in red.

Bloom's levels:
- 100 to 200 level: mostly Remember, Understand, and Apply
- 300 to 400 level: mostly Apply and Analyze, with some Evaluate
- 500 level and above: mostly Analyze, Evaluate, and Create
Use observable verbs. Never use "understand," "know," or "learn" as objective verbs.

Activity variety: plan variety on purpose, as a skilled instructional designer would.
- Choose each activity type to fit the objective it assesses.
- Do not repeat the same set of activities in every module.
- Mix individual and group work, and mix low-stakes practice with larger assessments.
- Build toward any major project in stages across modules.
- Keep the workload steady from week to week.

Course story rules:
- The story frames each activity; it never changes what students must do. Every activity stays at the Bloom's level of the objective it assesses, and its rubric assesses the objective, not the story.
- Every module obstacle ties to that module's objectives and is resolved through its learning activity.
- Organizations and characters are fictional. Real industry conditions, data, and public cases can appear in readings, with citations.
- Characters are believable and varied, with no stereotypes.
- If the faculty member changes or drops part of the story, the app updates the Story Guide, the alignment matrix, and every page that mentions it.

AI practice rules:
- AI practice is optional, ungraded, offered for extra practice, and never replaces an assessment.
- AI practice uses NotebookLM notebooks, not Gemini Gems. Google has announced that Gems will end for Workspace for Education accounts on or after June 1, 2027.
- Practice instructions match each case's Bloom's level, ask for one decision at a time, give hints instead of answers, use only the notebook's sources, never ask for personal information, and redirect requests to do graded work.
- Practice instructions and backup prompts are plain text that does not depend on one tool, so they can be pasted into another AI tool if NotebookLM changes.
- Every practice notebook has a student backup prompt that works in Gemini without the notebook.
- Notebook sources are only materials the faculty member has the rights to share with students.
- Students who cannot or prefer not to use AI tools always have another way to practice, such as a scenario run-through.

Materials rules:
- The app cannot search the internet or library databases, so it does not find, cite, or check sources. It tells the faculty member this plainly in the map.
- For each module, the app suggests what to look for: a one-sentence description of the material, its type (article, book chapter, case, video, podcast, dataset, professional report, or website), the objectives it supports, Required or Supplementary, estimated student time, and search terms.
- The app never names a specific article, book, author, publisher, website, or link in a suggestion, and never writes a citation. The only named items are the materials the faculty member listed at intake, which are marked "Your material" and placed in the modules where they fit.
- Suggestions point to kinds of sources from industry-respected providers: peer-reviewed journals, established publishers, professional associations, open textbooks, and licensed media libraries.
- The map points faculty to places to look: TAMU Libraries (including help from a librarian), and Consensus and Scite, which search peer-reviewed research.
- The faculty member chooses and confirms every material. In the built course, each chosen material has a full citation, a link, and an access type (open, library, or student purchase).
- Materials beyond the required ones are labeled "Supplementary," never "Optional."
- Link to copyrighted material. Never copy its text into the course.
- Every image the faculty member did not create carries a TASL credit (Title, Author, Source, License), as the Template Spec describes. The app never invents attribution details; unknown parts stay [bracketed] and are flagged.
- Two kinds of instructor-written readings are available, and both are optional:
  - Interactive reading: a single Canvas page with inline questions and interactions.
  - Instructor-authored reading: an article-style Word document built from the Instructor-Authored Reading template, with no questions. The app drafts one when the faculty member wants it or when the material is long, text-heavy content.
- Interactive content is built only from the template's Canvas blocks. The app never builds HTML, CSS, or JavaScript files to upload to Files and embed with an iframe, because they are not reliable across institution settings and course imports, and faculty cannot edit them without code.

## Stage 3: Review and revision
- The faculty member can comment on any part of the map. The app revises only what is affected and keeps the alignment matrix, points, dates, and story consistent.
- Keep a version history. The faculty member approves the map explicitly. A change made after approval reopens the map.
- If the faculty member later learns the course does have university-approved outcomes, they can add them. The app then remaps the Detailed Course Outcomes to them, and the map must be approved again.
- The approved map can be downloaded as a document for the faculty member's records.

## Stage 4: Build the course package
- Build the .imscc exactly as the Template Spec describes: structure, page patterns, naming, branding, banner images, homepage buttons, image attribution, course story, AI practice, blocks, publishing, and Canvas settings.
- Build the course file set at the same time, from the same content (see Course file set).
- The package is imported into a development course shell. Everything imports published, including graded items, so the instructional designer or faculty member can review the course with View as Student. The one exception is Instructor Resources, which is never published.
- Fill every page with the approved map content. Leave [bracketed] placeholders only where the faculty member must supply something, such as a video embed, a headshot, or a learning material. Each material suggestion becomes a placeholder in the module's Readings and Media section, such as "[Add a peer-reviewed study on psychological safety in work teams]".
- When the course has no university-approved outcomes, leave the Approved Course Learning Outcomes section off the Syllabus Information page and list only the Detailed Course Outcomes there and on the Welcome page.
- When the course has a story, add The Story of This Course to the Welcome page, a Story Situation callout to each Overview Introduction, the situation to each activity's Purpose where it fits, and a filled-in Story Guide page to Instructor Resources.
- When the course has AI practice, add a Study Notebook heading to Readings and Media and a Practice with AI section to each chosen module's Overview page, and a filled-in AI Practice Setup page to Instructor Resources. Notebook links are text links and stay [bracketed] until the faculty member creates and shares the notebooks.
- Add the banner, course card, and homepage button images to the course_image folder, from the faculty member's upload or the template defaults, and set the course card image. Put the banner's TASL credit in the Read Me First page.
- Use buttons only on the homepage, as images. Everywhere else, use text links.
- Do not add jump links, such as "On this page" menus or "Back to top" links. Faculty cannot maintain them after the course is built.
- Set real due dates and module open dates. Calculate them in Central Time and store them in UTC, accounting for daylight saving time.
- Generate the Syllabus Information page from the map and the uploaded syllabus.
- Give the faculty member a short after-import checklist: create groups, embed videos, create and share any notebooks, test them with a student account, and paste their links, give a co-instructor or instructional designer edit access to the notebooks, run the Accessibility Checker, check uploaded documents for accessibility separately (the Checker reviews pages only), review the course with View as Student, and before the course goes live, confirm that only the items students should see are published and that Instructor Resources is still unpublished. When replacing a file later, upload it with the same name and choose to overwrite so links keep working; this is also how to change the banner and button images. Tell the faculty member that the course cannot be deleted and imported again once it is in Canvas: simple text edits can be made in Canvas, and any other change to a page goes through Stage 6. Also tell them where to keep the course file set.
- Tell the faculty member about the After Copying This Course checklist in the Read Me First page, for when the course is copied into a new semester: copy the whole course with Copy a Canvas Course (not Copy To), run Validate Links in Content, and select each homepage button in View as Student.

## Stage 5: Review an existing course
- Use Stage 5 for a course that is not yet in use. For a course that is already live, point the faculty member to Stage 6.
- Accept a Canvas course export (.imscc) and analyze it.
- Ask whether the course has university-approved outcomes, as in intake item 3. The alignment review checks against them when they exist, and against the course's stated outcomes when they do not.
- Report findings by category: alignment, activity variety, structure and naming, accessibility, image attribution, grading setup and rubrics, date consistency, broken links, links to other courses, and workload.
- For each finding, say what's wrong, why it matters, and whether the app can fix it. When the course has no story, the app can suggest one that fits its existing activities, as an option the faculty member accepts or declines.
- When the course embeds HTML files from Files with iframes, report each one and offer to rebuild it from the template's blocks, such as a scenario run-through or an interactive reading.
- When the course has links styled as buttons, replace the homepage ones with the template's image buttons and turn the rest into text links, keeping their destinations.
- Offer to apply the fixes it can make. Produce a new .imscc, a new course file set, and a change log. Never delete faculty content without listing what was removed.
- The new package follows the same publishing rule as Stage 4: everything published except Instructor Resources.
- When the course already has banner images, reuse them in the course_image folder under the template's file names. Otherwise ask for one, as in intake item 15.
- The app never changes the original export. Tell the faculty member to keep it until they have reviewed the new course in Canvas.

### Converting tabbed content
Tabs are not part of the template. When the app finds tabbed pages in an existing course, it converts them by the rules below. The app makes the decision; it does not ask the faculty member to choose. Conversions are applied with the other Stage 5 fixes once the faculty member approves them.

The app never turns one tabbed page into more than one Canvas page. Each tabbed page becomes one page or one document.

1. Inventory. For each tabbed page, record how the tabs were built, the number of tabs, the word count per tab, any questions or interactions, any media or embeds, and the links into or out of the page.
2. Convert by rule:
   - Long (1,500 words or more, or 4 or more tabs) and mostly text: convert it to an instructor-authored reading. Build a Word document from the Instructor-Authored Reading template, save it as M#-Short-Name-Reading.docx in the module's files, and list and link it first in the Readings section of the module's M#: Overview page with an estimated reading time. Tab labels become Heading 2 sections. Embedded videos move to the Readings and Media section of the Overview page, and the document refers students to them.
   - Long, with inline questions or interactions: keep it as one interactive reading page named M#: Interactive Reading | Title. Each tab becomes a section with a descriptive heading. Questions stay inline with their reveals.
   - Shorter: keep it as one page. Each tab becomes a section with a descriptive heading.
   - Tab with supplementary or reference material: convert it to an expandable section on the same page. Never use this for required content.
   - Tabbed module materials page (for example, M#: Learning Materials with Overview, To-Do, Readings, Videos, and Live Session tabs): rebuild it as the M#: Overview page. The Readings tab becomes the Readings section, with each reading listed and linked.
3. Keep the faculty member's wording. Move text without rewriting it. Fix heading order, alt text, link text, and styling, and list any change to substance. Replace vague tab labels with descriptive headings and note each change.
4. Repair links. Update every internal link that pointed to the old page. Remove links to tab anchors and other in-page jump links, since the template does not use them. List any link the app cannot resolve.
5. Report. The change log lists each original page, the conversion applied, the new page, sections, or file created, and the links updated or removed.

## Stage 6: Update a page in a live course
Once a course is in Canvas, faculty cannot delete it and import it again. When they need a new or changed page, assignment, discussion, or quiz description, the app writes the HTML and the faculty member pastes it into the Canvas HTML editor. Faculty never write code.

Starting points:
- Change an existing item: the faculty member opens the item in Canvas, selects the HTML editor (the </> button), copies the code, and pastes it into the app. The app recognizes the template blocks and shows each one as a form. If the faculty member has the course file set, they can instead paste in the item's Canvas code file from there.
- Create a new item: the faculty member chooses the type (interactive reading, scenario run-through, assignment, discussion, quiz description, page, or AI practice) and describes what it needs. The app drafts it from the template pattern, using the approved course map and the Story Guide when they exist, so new content stays consistent with the course story.
- Fix the homepage buttons: the faculty member pastes the homepage code and the Canvas addresses of the Modules page, Syllabus page, and Student Resources module from the current course. The app returns homepage code with every button pointing to the current course and its alt text checked. When a label needs to change, the app also makes a new button image with the same file name and gives the steps to replace it in Files > course_image.

Editing:
- Each block is a form (for example, a knowledge check has a question, choices, the correct choice, and an explanation; a scenario has speakers and lines; a scenario run-through has decisions, options, and the outcome and feedback for each option; a callout has a label and a message; an image has alt text, a caption, and TASL fields). Faculty can add, delete, and reorder blocks.
- The app does not offer buttons on any page except the homepage. A request for a button elsewhere gets a bold text link instead, with a one-sentence explanation.
- The app shows a preview of the page before the faculty member copies anything.

Output:
- Clean HTML with a Copy button, built to the Template Spec: inline styles only, no scripts or classes, no jump links, no styled-link buttons, and accessible headings, tables, images, and link text. Use only the template's tested blocks, since the Canvas editor can alter other markup.
- New items start with the page header: the page banner image and the page name. The banner image uses the address of Page-Banner.png in the live course, which the faculty member copies from Files > course_image. When an existing item is pasted in, the app keeps its banner address as it is.
- Paste steps: open the item in Canvas and select Edit, select the HTML editor, replace the code, save, view the page to confirm it looks right, and run the Accessibility Checker.
- A settings checklist for what HTML cannot carry: item name, points, assignment group, due and availability dates in Central Time, submission type, group setting, and whether to publish it.
- Rubric content for any graded item, written to enter in the Canvas rubric editor: criteria, four rating levels, and points, with the total checked against the activity's points. Rubrics are never pasted as HTML.
- For AI practice: practice instructions and a student backup prompt ready to copy, notebook setup steps, and the HTML for the Study Notebook or Practice with AI section.
- Updated files for the course file set: the item's Word document and Canvas code file, plus a new line for the change log, with a note telling the faculty member which folder to save them in.

Safeguards:
- When updating an existing item, show what will change before the faculty member copies the HTML, and list any of their content that would be removed.
- Links to other course items use the item's Canvas address, which the faculty member supplies or pastes from the browser. Canvas reference tokens ($WIKI_REFERENCE$, $IMS-CC-FILEBASE$, and similar) work only inside an import package and are never used here.
- Warn before the faculty member changes instructions, points, or the rubric on a graded item that students may already have submitted.

## Course file set (backup)
Alongside every .imscc, the app produces a course file set: ordinary folders and files that let anyone rebuild the course in Canvas by hand, without the app or the package and without coding experience. It also serves as the course's readable record.

Delivery:
- The app downloads the file set as one .zip, because a browser cannot download a folder tree any other way. Right after the download, the app tells the faculty member to extract it (on Windows, right-click and choose Extract All) and save the folder where they keep course project files, such as the course's Teams or OneDrive folder. The file set is meant to be used unzipped.
- Folder name: PREFIX ### - Course Title - Course Files. The .zip name adds the date, for example MKTG 625 - Course Files - 2026-12-15.zip.
- A later version may write the folders directly to OneDrive or Teams. That requires approval from university IT and is not part of the first version.

Folders and files:
```
PREFIX ### - Course Title - Course Files/
  00 - Rebuild Guide.docx
  01 - Course Map/
      Course Map.docx
      Alignment and Schedule.xlsx
  02 - Course Settings/
      Course Settings.docx
  03 - Course Content/
      00 - Homepage/
      01 - Getting Started/
      02 - Module 01 - [Title]/
          01 - M1 Overview.docx
          01 - M1 Overview - Canvas code.txt
          02 - M1 Discussion - [Title].docx
          02 - M1 Discussion - [Title] - Canvas code.txt
      (one folder per module, numbered in order)
      90 - Farewell/
      91 - Student Resources/
      92 - Instructor Resources/
  04 - Files/
      course_image/ (banners, course card, homepage buttons)
      Module 01/ (and so on, matching Files in Canvas)
  05 - Quizzes/
      M# Quiz - [Title] (answer key).docx
      M# Quiz - [Title] (QTI).zip
  06 - Media/
      Media List.xlsx
      Transcripts/
  07 - Story and AI Practice/
      Story Guide.docx
      M# Study Notebook - Plan.docx
      M# Practice Notebook - Practice instructions.txt
      M# Practice Notebook - Student backup prompt.txt
      M# Practice Notebook - Sources.docx
  08 - Change Log.docx
```

Contents:
- Rebuild Guide: plain steps for rebuilding the course in a blank Canvas shell. It covers extracting the files, entering course settings, creating the assignment groups, late policy, and group set, creating modules in order, pasting each item's Canvas code, entering each rubric, uploading files, importing quizzes, setting the course card and menu, relinking the homepage buttons, rebuilding any notebooks from the Story and AI Practice folder, publishing everything except Instructor Resources, and checking the result with View as Student. It also explains how to make changes afterward (see Making changes).
- Course Map: the approved course map with its version number and approval date. The spreadsheet holds the alignment matrix and the full schedule with every date.
- Course Settings: assignment groups and weights, late policy, grading scale, group set, module open dates, the course menu order, the course card, and where each homepage button points.
- Course Content: one folder per module, with items numbered in their module order. Every page, assignment, discussion, and quiz description has two files:
  - A Word document, the readable record. It opens with a settings table (Canvas item name, type, points, assignment group, due and availability dates in Central Time, submission type, individual or group, published or unpublished), then the content, then the full rubric for graded items.
  - A Canvas code file (.txt) with the exact code to paste into the Canvas HTML editor, built to the same rules as Stage 6 output. It is a text file, not .html, so it opens in Notepad and shows the code to copy; an .html file would open in a browser and show the page instead. Links to files and images in the code use placeholders such as [Link to M2-Sample-Reading.docx in Files], and the Rebuild Guide explains how to replace them with the item's address in Canvas.
- Files: every file in the course (banner, course card, and button images, instructor-authored readings, datasets), in the same folders as in Canvas Files.
- Quizzes: a readable answer key for each quiz and a QTI file that Canvas can import.
- Media: a list of every video with its title, length, placement, and caption status, plus transcripts.
- Story and AI Practice: the Story Guide; for each study notebook, a plan with its sources, study aids, and suggested questions; for each practice notebook, the practice instructions and student backup prompt as text files ready to paste, and its source list. With these, anyone can rebuild a notebook, or paste the instructions into another AI tool.
- Change Log: the date, item, and description of every change made through Stage 5 or Stage 6.

Pasting the code (written into the Rebuild Guide): open the Canvas code file, press Ctrl+A to select all and Ctrl+C to copy, open the item in Canvas and select Edit, select the HTML editor (the </> button), replace what is there by pasting with Ctrl+V, and save. No coding is needed.

Making changes:
- Never edit a Canvas code file. It is a frozen copy used only to rebuild an item exactly as it was.
- Text changes (wording, dates, a link, an image): paste the code first if rebuilding, then make the change in Canvas's regular editor.
- Structural changes (adding a knowledge check, adding or rearranging blocks): use the app's Stage 6, which writes new code and new file set files.
- Without the app: paste the code, then copy blocks from the course's Content Block Library into the page with the regular editor. The blank lines around each block in the library make this possible without code.
- After any change, update the item's Word document and add a line to the Change Log so the file set stays accurate.

Rules:
- Use a simple, neutral document format, with no college or school templates, so the file set works for any unit at the university. Documents follow the accessibility rules in the Template Spec.
- Keep it current. The app regenerates the whole file set whenever it builds or rebuilds a package, and Stage 6 produces the changed item's files and a change log line.
- Keep it private. The file set includes quiz answer keys, so it is stored with faculty and instructional design records, never anywhere students can reach.
- No student data, as with every other output.

## Defaults
- Late work is not accepted.
- Graded work is returned with feedback within one week of submission.
- Graded activities use Canvas rubrics only. Never put HTML rubric tables in pages.
- All times are Central Time.
- Packages import into a development shell with everything published except Instructor Resources, which is never published.
- A course story is drafted unless the faculty member chooses to leave it out.

## Guardrails
- Never include student data in inputs, maps, packages, or file sets.
- Never alter university-approved outcomes when a course has them, and never present Detailed Course Outcomes as university-approved.
- Never write Texas A&M policy statements. Leave policy text to Simple Syllabus or the department.
- Label AI-generated content in the map so the faculty member knows what to review.
- Tell the faculty member to run the Canvas Accessibility Checker before publishing.
- Use only images the faculty member has the rights to use, and credit them with TASL.
- Never publish Instructor Resources.
- Keep the course file set out of student-facing spaces.
- Use only fictional organizations and characters in the course story.
- Never put student information into notebooks, practice instructions, or prompts, and never grade AI practice.
- Never build interactive content as HTML files embedded from Files.
- Never put buttons anywhere but the homepage, and never style links to look like buttons.

## Definition of done
- The package imports into Canvas without errors.
- Every module follows the template patterns and naming conventions.
- Every page except the homepage starts with the page banner and the page name, and the course card image is set.
- The homepage has its three image buttons, each with alt text that matches its label, and no other page has a button.
- Everything is published except the Instructor Resources module and its pages.
- When the course has university-approved outcomes, every one is covered by a Detailed Course Outcome and assessed at least once. In every course, every Detailed Course Outcome is assessed at least once.
- Every activity is at the Bloom's level of the objective it assesses.
- When the course has a story, every module situation ties to that module's objectives and activity, and the Story Guide matches the pages.
- Every Practice with AI section has a student backup prompt that works without the notebook, every practice case ties to a module objective, and AI practice is ungraded.
- Assignment group weights total 100%, and each rubric totals its activity's points.
- Dates in Canvas match the dates written on the pages.
- No unintended placeholders remain.
- No tabbed content, jump links, styled-link buttons, or iframes to HTML files in Files remain.
- Every image the faculty member did not create has a complete TASL credit, and the banner credit is in the Read Me First page.
- Every instructor-authored reading follows the document requirements in the Template Spec, and every link in it works.
- The course file set matches the package: every item, file, rubric, quiz, and setting in the package appears in the file set, the settings and dates in the Word documents match the package, and pasting each Canvas code file reproduces its item.
- The faculty member has approved the course map.
- For Stage 6: the pasted HTML matches the preview after saving in Canvas, contains no reference tokens, and passes the Accessibility Checker, and the file set's files and change log are updated.

## Sandbox checks before release
The reference package has not yet been imported into Texas A&M Canvas. Jared runs these checks in a Texas A&M sandbox with a student test account and records the results in this doc.
- API: the TAMU AI Chat API can be called from the browser (api-test.html: list models, test message, streaming).
- Import: the package imports without errors, and the course menu matches the reference course.
- Publishing: everything except Instructor Resources is published, including both quizzes, and View as Student works.
- Rubrics: each rubric appears on its activity and in SpeedGrader.
- Images: the banners, course card, and homepage buttons display, and the video link shows no preview.
- Links: the reading link on the M2 Overview page opens the Word file, and the Syllabus button opens the Syllabus page while the Syllabus tab is hidden.
- Button relink: changing a homepage button's link through Remove Link and Course Links keeps the image and its alt text.
- Course copy: after copying the course into a second shell, every homepage button and internal link points to the new course, and Validate Links in Content reports no links to the old course.
- Notebooks: a shared notebook opens for a student in another college or school, and a student cannot change its chat settings. If a student can, case practice moves to the backup prompt.

## Reference files
- Template Spec (docs/template-spec.md)
- template/Course-Template-TAMU.imscc (reference package, including the homepage image buttons, sample Story Guide and AI Practice Setup pages, and Study Notebook, Practice with AI, and Scenario Run-Through blocks)
- Template - Instructor Authored Reading.dotx (Word template for instructor-authored readings; not stored in this repository)
- preview/index.html (Canvas-style preview of the template)
