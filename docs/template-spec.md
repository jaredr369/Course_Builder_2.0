# Course Template Spec

The reference package template/Course-Template-TAMU.imscc is the source of truth. Every course the app builds follows this spec.

## Course structure
- Homepage (front page, in no module): the home banner image, the course code, title, instructor, and term as text, a welcome line, and the course's only buttons, three image buttons of the same size (see Homepage buttons):
  - Start Course: opens the Modules page
  - Syllabus: opens the Canvas Syllabus page; faculty can point it at Simple Syllabus
  - Student Resources: opens the Student Resources module
- Getting Started: Welcome (with The Story of This Course section when the course has a story), Meet Your Instructor, General Q&A (ungraded), a Learning Activities subheader, Discussion | Class Introductions, Quiz | Syllabus Acknowledgement
- Modules 1 to N: M#: Overview, an optional M#: Interactive Reading page, a Learning Activities subheader, then the activities
- Farewell: Course Farewell page with a course evaluation reminder
- Student Resources: Canvas Resources, University Resources, Mental Health Resources
- Instructor Resources (never published): Read Me First, Content Block Library, Syllabus Information for Simple Syllabus, Story Guide, AI Practice Setup

## Publishing
- The package is imported into a development course shell, so everything imports published except Instructor Resources. This lets the instructional designer or faculty member review the course with View as Student.
- This includes graded items: assignments, graded discussions, and quizzes.
- Instructor Resources, the module and all of its pages, is never published, in the development shell or the live course.

## Course navigation
- Students move through the course with Canvas's Previous and Next buttons at the bottom of each module item, or with Modules in the course menu. Pages do not add a third way to navigate: no links from one module item to another, such as links in To-Do tables. This also keeps faculty from having to maintain those links.
- The course menu is set in course_settings.xml (tab_configuration) and copied as is from the reference course.
- Visible, in order: Home, Announcements, a tool, Modules, Grades, a tool, People, then eight more tools. Hidden: Assignments, Discussions, Pages, Files, Syllabus, Outcomes, Quizzes, Collaborations, Rubrics, and the remaining tools.
- Tools are Canvas tools (LTI apps) enabled for Texas A&M courses, such as Simple Syllabus. The package refers to them by ID and does not define them, so the menu works only when the course is imported into Texas A&M Canvas.

## Naming conventions
| Item | Pattern | Example |
|---|---|---|
| Module | Module #: Title | Module 3: Pricing Strategy |
| Overview page | M#: Overview | M3: Overview |
| Interactive reading page | M#: Interactive Reading \| Title | M3: Interactive Reading \| Price Elasticity |
| Discussion | M#: Discussion \| Title | M3: Discussion \| Dynamic Pricing |
| Assignment | M#: Assignment \| Title | M3: Assignment \| Pricing Memo |
| Group assignment | M#: Group Assignment \| Title | M3: Group Assignment \| Market Plan |
| Quiz | M#: Quiz \| Title | M3: Quiz \| Pricing Concepts |
| File | M#-Short-Name.ext | M3-Case-Data.xlsx |
| Instructor-authored reading | M#-Short-Name-Reading.docx | M3-Pricing-Reading.docx |
| File folder | Module # | Module 3 |
| Banner and course card images | Home-Banner.png, Page-Banner.png, Course-Card.png | in the course_image folder |
| Homepage button images | Start-Course.png, Syllabus.png, Student-Resources.png | in the course_image folder |
| NotebookLM study notebook | [PREFIX ###] Module # Study Notebook | MKTG 625 Module 3 Study Notebook |
| NotebookLM practice notebook | [PREFIX ###] Module # Practice Notebook | MKTG 625 Module 3 Practice Notebook |

## Banner images
- Three images, all stored in web_resources/course_image/ (Files > course_image in Canvas):
  - Home-Banner.png, 1224 × 323: top of the homepage
  - Page-Banner.png, 1224 × 125: top of every other page, assignment, discussion, and quiz description, with 16px of space above and below it
  - Course-Card.png, 524 × 292: the Canvas course card on the Dashboard, set in course_settings.xml (image_identifier_ref)
- Banners contain no text. They are decorative: alt="" and role="presentation". The course card shows the course title and code on a maroon band.
- Faculty upload one wide image (at least 1224 pixels wide) at intake. The app crops it into both banners and builds the course card with the course title on a maroon band. For the thin page banner, the app chooses a strip that does not cut through faces. With no upload, the app uses the template's default images (a meeting scene created with Google Gemini).
- Faculty must have the rights to the image (their own photo, a licensed library, or an openly licensed source). The app asks them to confirm this and collects its TASL details (see Image attribution).
- Because the banners are decorative, their credit goes in the Read Me First page rather than under each banner.
- Because every page points to the same two files, faculty can change the look of the whole course by uploading a new image with the same name and choosing to replace the existing file.

## Homepage buttons
The homepage holds the course's only buttons. Every other page uses ordinary text links.
- Why images: Canvas's editor can strip the styling from a link when faculty edit it, which turns a styled-link button into plain text or hides it. An image keeps its look no matter how the link changes.
- Images: Start-Course.png, Syllabus.png, and Student-Resources.png in web_resources/course_image/. Each is 260 × 64 at display size (built at three times that for sharp display), Aggie Maroon with a white label in a bold sans-serif, with rounded corners. tools/make_buttons.py builds them.
- Markup: each image is wrapped in a link, with width="260", max-width 100%, and height auto. The alt text is exactly the words on the button, and the link has a matching title.
- Links: Start Course points to the Modules page ($CANVAS_COURSE_REFERENCE$/modules), Syllabus to the Canvas Syllabus page, and Student Resources to its module. Pointing Start Course at the Modules page instead of one module means one fewer item-specific link to break when a course is copied.
- Labels: short, with strong contrast. Text in an image does not reflow or translate, so labels stay to two or three words and the alt text always matches.
- Changing a link: the Read Me First page explains it with no code (select the image, Remove Link, add a Course Link, check the alt text).
- Changing a label: the app makes a new image, and the faculty member uploads it to course_image with the same file name, replacing the old one.
- After a course copy: Canvas normally updates links to the new course, but a link can still point to the old one. The Read Me First page has an After Copying This Course checklist: copy the whole course with Copy a Canvas Course (not Copy To), run Validate Links in Content, and select each button in View as Student.

## Image attribution
- Every image the faculty member did not create is credited using TASL: Title, Author, Source, License.
- Format: "Title" by Author, Source, License. Link the title to the image's source page and the license name to the license deed when they exist. Example: "Team Meeting" by Jane Doe, Unsplash, Unsplash License.
- On pages, the credit is the second line of the image caption, below the caption text. In Word readings, it follows the figure caption.
- AI-generated images name the tool as the author and say they are AI-generated, with "no license (AI-generated)" as the license, unless the tool's terms say otherwise. Example: "Team Meeting" by Google Gemini (AI-generated image), Google Gemini, no license (AI-generated).
- The faculty member's own photos need no credit. Decorative banners are credited in the Read Me First page. Button images made by the app need no credit.
- The app never invents attribution details. When any part is unknown, it leaves a [bracketed] placeholder and flags it for the faculty member.

## Course story
A course story is strongly suggested for every course. The app drafts one by default, and the faculty member can change it or leave it out.
- Setting: one fictional organization that fits the discipline and course level.
- Characters: one to three fictional protagonists with roles, goals, and room to grow. Students follow them or join them in a stated role. The cast is believable and varied, with no stereotypes.
- Modules: each module takes place in a different part of the organization (a department, site, or situation). Each brings an obstacle tied to that module's objectives, and the learning activity is how students help solve it.
- Arc: obstacles build toward a final challenge that lines up with the major project or final assessment.
- Bloom's alignment: the story frames each activity but never changes what students must do. Every activity stays at the Bloom's level of the objective it assesses, and its rubric assesses the objective, not the story.
- Real organizations and people never appear as characters. Real industry conditions, data, and public cases can appear in readings, with citations.
- Where the story appears:
  - Welcome page: The Story of This Course section, with a short introduction to the organization, a Meet the Team dialogue box, and the students' role.
  - Overview pages: a Story Situation callout ("THIS MODULE AT [ORGANIZATION]") at the top of the Introduction.
  - Interactive readings and scenario run-throughs: scenario and knowledge-check blocks use the characters and situations.
  - Activities: the Purpose section can open with the situation.
  - Story Guide page (Instructor Resources): setting, characters, a Module Situations table (module, setting, situation and obstacle, objectives, activity, Bloom's level), and consistency notes.

## AI practice
AI practice uses NotebookLM, which Texas A&M students and faculty can use with their university accounts. Each module can have up to two notebooks. Both are optional and ungraded, and the app suggests where each helps most.
- Study notebook: holds the module's readings and other sources the faculty member has the rights to share. Its chat uses NotebookLM's built-in Learning Guide setting, so faculty write no instructions. The faculty member creates and checks study aids (such as a study guide, flashcards, or an audio overview) and gives students suggested questions. Best for reading-heavy modules.
- Practice notebook: runs short cases set in the course story. Its chat uses Configure Chat > Custom with practice instructions the app drafts: a menu of two to four cases tied to the module objectives and listed from lower to higher Bloom's level, one decision at a time, consequences in character, hints rather than answers, feedback after each decision, and a debrief tied to the objective. It uses only the notebook's sources, never asks for personal information, and redirects requests to complete graded work. Use it for modules whose objectives are at Apply or higher.
- Student backup prompt: a short version of the case practice that students paste into Gemini if the notebook link does not work. It always appears on the page.
- Practice instructions and backup prompts are written as plain text that does not depend on NotebookLM, and they are kept in the course file set. If the tool changes, faculty paste the same text into another AI tool.
- Gemini Gems are not used. Google has announced that Gems will end for Workspace for Education accounts on or after June 1, 2027.
- Sharing and ownership: notebooks from Texas A&M accounts can be shared only with other Texas A&M accounts. The faculty member's account owns each notebook, so the AI Practice Setup page tells them to give edit access to a co-instructor or the course's instructional designer.
- Before first use: test each notebook with a student account. Confirm that students in other colleges and schools can open it, and check whether students can change its chat settings. If they can, case practice moves to the backup prompt and the study notebook stays.
- On Overview pages (text links, not buttons):
  - Study notebook: a Study Notebook heading at the end of Readings and Media, with a one-sentence description, a bold text link to the notebook ("Open the Module # Study Notebook"), and a reminder to sign in with the university account and check answers against the readings.
  - Practice notebook: a Practice with AI section after Readings and Media, with a one-sentence description, a bold text link to the notebook, the backup prompt in an expandable section, and a Before You Start callout (sign in with the university account, no personal information, check answers against course materials, follow the syllabus AI expectations, and another way to practice for students who prefer not to use AI).
- AI Practice Setup page (Instructor Resources): how AI practice works in the course, steps to build and share each notebook, the practice instructions, the backup prompt, suggested student questions, the before-first-use test, sharing and ownership, and ground rules.
- Ground rules: AI practice is never graded, never replaces an assessment, and never receives student information. Students who cannot or prefer not to use AI tools have another way to practice, such as a scenario run-through or the interactive reading's knowledge checks. Course AI expectations go in the syllabus in the department's approved language.

## Scenario run-throughs
A scenario run-through is ungraded case practice built from Canvas blocks, with no AI. It can go on any page and works for every student.
- A short scene at the story's organization, then two to four decisions. Each decision lists its options, and each option has an expandable section with what happens next and feedback tied to the objective.
- A Debrief callout explains the strongest path and points to the reading that supports it.
- For practice with retakes and answer feedback, an ungraded Canvas practice quiz can be used instead.

## Page patterns
- Page header, on every page except the homepage: the page banner image, then the plain page name as a heading (Pricing Memo, or the module topic on Overview pages) with a maroon rule below it. The heading never repeats the Canvas page title's "M#: Type |" prefix.
- Overview page, in order: Introduction (opening with the Story Situation callout when the course has a story, then the overview video), Objectives (each tagged with its course outcome), To-Do table, Readings and Media (Required, then a Supplementary heading with an expandable "Go Further: Supplementary Resources" section, then Study Notebook when the module has one), Practice with AI (when the module has a practice notebook), Live Session (only if used), and a Questions callout.
  - To-Do table: each task with its due date and time in plain text. Activity names are not links; students reach the activities with Next or Modules.
  - Readings section: lists and links each reading. When the course is built, readings the faculty member has not yet chosen appear as [bracketed] placeholders that describe what to add, taken from the course map's material suggestions. Instructor-authored readings are listed first, with an estimated reading time and link text that names the document and file type, for example "Pricing Strategy Reading (Word)." A reading students must finish before an activity also appears in the To-Do table, as plain text that points to the Readings and Media section.
  - Use "Supplementary," not "Optional," for materials beyond the required ones.
- Interactive reading page (optional, one per module at most): a single page with descriptive section headings, images with captions and TASL credits, scenario dialogue, inline knowledge checks with reveals, tables, and a Key Takeaway callout. Long content stays on one page; it is never split across several pages.
- Assignment page: At a Glance table, Purpose (with the objectives it supports, and the story situation when there is one), Instructions, Working in Your Group (group work only), Submission Requirements, a Deadlines and Feedback callout, and a Rubric section that tells students where to find the Canvas rubric.
- Discussion page: At a Glance table, Prompt, Guidelines, a Deadlines and Feedback callout, and a Rubric section.
- Quiz description: purpose and an At a Glance table (points, questions, attempts, time limit, due date).
- Pages have no footer line or "Select Next" message. Canvas already shows Previous and Next buttons at the bottom of every module item.

## Instructor-authored readings
An instructor-authored reading is an article. It has no questions or interactions; those belong in an interactive reading page.
- Template: build every reading from the Instructor-Authored Reading template ("Template - Instructor Authored Reading.dotx") and use its styles. Delete the style guide page.
- Format: Word (.docx). Produce a tagged PDF only when the faculty member asks for one.
- Location: web_resources/Module #/, named by the pattern in the naming table.
- Sections, in order:
  1. Title (Heading 1)
  2. Overview: purpose, context, and why the topic matters
  3. Topic sections (Heading 2, with Heading 3 below as needed)
  4. Conclusion: key takeaways and implications
  5. References in APA format
  6. Use of AI: kept by default for app-drafted readings, with a statement the faculty member can edit
- Images: each figure has alt text, a caption, and a TASL credit when the faculty member did not create it.
- Video and data callouts: when a reading refers to a course video, name the video by its title and list any code or data files students need for it. Videos stay in Canvas, in the Readings and Media section of the Overview page.
- No footer citation, and no links to internal guides or team sites. Bracketed instructions in the template state the rule itself (for example, "Use APA 7 format").
- Document properties: set the title property to the reading's title and the author to the faculty member.
- Do not add a classroom-use disclaimer.

## Branding
- Aggie Maroon #500000 and white lead. Supporting colors: #3c001c (dark), grays #f6f6f6, #eaeaea, #d1d1d1, #707070, and text #202020.
- Use the default Canvas font, including in prompt boxes.
- No CidiLabs or other theme classes.
- Word readings use the template's style colors: Heading 1, Heading 2, and Heading 4 in #500000; Heading 3 in #5F5F5F; subtitle in #4D4D4D; Heading 5 in #000000; Heading 6 in #6E6E6E (changed from about #7C7C7C, which fell below WCAG AA contrast). All pass WCAG AA on white.

## Canvas editor rules
- Put all styling inline on each element. Never use <style> blocks, scripts, or classes. The one exception is Canvas's own inline_disabled class (see video links below).
- Use <strong> for bold. Never rely on font-weight, which Canvas can strip.
- Type labels that should appear in capitals as capitals. Never use text-transform.
- Give lists explicit left padding (padding-left: 28px) so markers stay inside boxes.
- Use details/summary for answer reveals, scenario options, and supplementary content.
- Do not use jump links, such as "On this page" menus or "Back to top" links. Faculty cannot maintain them in the Canvas editor after the course is built.
- Do not link from one module item to another (see Course navigation). Links that stay: readings and files, outside resources, image credits, shared notebooks, the homepage buttons, and the General Q&A link on Meet Your Instructor.
- Do not style links to look like buttons. Canvas's editor can strip that styling when a link is edited. Buttons exist only on the homepage, as images (see Homepage buttons). Everywhere else, use a plain or bold text link whose text names the destination.
- Do not build interactive content as HTML, CSS, or JavaScript files uploaded to Files and embedded with an iframe. Whether scripts run depends on institution security settings, embeds can fail after a course import, and faculty cannot edit them without code. Use the template's blocks instead.
- Video links: a plain link to a YouTube or other video site gets class="inline_disabled" so Canvas does not add a video preview under it. This is the same setting as the editor's "Disable inline preview" link option, so faculty can turn it on or off without code. Videos meant to play on the page are embedded on purpose, with captions and a transcript.
- Banner images scale with the page: width 100%, max-width 1224px, height auto.
- Internal links and images use Canvas reference tokens ($WIKI_REFERENCE$, $CANVAS_OBJECT_REFERENCE$, $CANVAS_COURSE_REFERENCE$, $IMS-CC-FILEBASE$).
- Do not use tabs. Convert existing tabbed content as described in the Project Instructions, Stage 5.

## Content blocks
Page header (banner image and heading), section heading, callouts (note, tip, important), Story Situation callout, dialogue or scenario box, knowledge check (multiple choice with a reveal), Study Notebook, Practice with AI section, Scenario Run-Through, video placeholder with a transcript section, image with caption and TASL credit line, At a Glance table, data table, and expandable section. There is no button block; the homepage buttons are the only buttons. Each block works when copied and pasted into another Canvas page. In the Content Block Library, each block has a blank line above and below it so it can be selected and pasted cleanly.

## Accessibility
- Headings go in order and start at Heading 2 inside page content.
- Informative images have alt text. Decorative images, including the banners, are marked decorative. Button images have alt text that matches their label exactly.
- Link text names the destination.
- Every video has accurate captions and a transcript.
- Tables have captions and header cells with scope.
- Color never carries meaning alone, and text contrast meets WCAG 2.1 AA.
- Text in images is limited to the three homepage buttons and the course card, with short labels and strong contrast.
- Instructor-authored documents use Word heading styles in order, headings that describe their content, alt text on every informative image, table header rows, a document title and language setting, and link text that names its destination without Canvas text such as "Links to an external site." The Canvas Accessibility Checker does not check files, so the app builds documents to these rules and the after-import checklist reminds faculty to check files separately.

## Grading and settings
- Assignment groups are weighted (percent). Default weights: Getting Started 5, Discussions 25, Assignments 30, Group Assignments 25, Quizzes 15. Replace them with the approved grading plan.
- Late policy: 100% deduction on late submissions. Faculty can still excuse a submission or change a score by hand.
- Rubrics: Canvas rubrics only, defined in rubrics.xml, attached to each graded assignment and discussion, set for grading, and reusable. Four levels (Exemplary, Proficient, Developing, Beginning) in whole points, totaling the activity's points.
- Group work uses a group set named Project Groups. Groups are created after enrollment.
- Quizzes use Canvas Classic Quiz (QTI) format.
- Dates are calculated in America/Chicago and stored in UTC. Module open dates are set as module unlock dates.
- Published state: everything imports published except the Instructor Resources module and its pages, which are never published (see Publishing). In the package: assignments use workflow_state "published," graded discussions use "active" with their assignment "published," and quizzes use available "true" with workflow_state "available." The quiz setting is to be confirmed in the sandbox (see the Project Instructions).
- Course card: course_settings.xml points image_identifier_ref at Course-Card.png.
- Course menu: course_settings.xml carries the tab_configuration described under Course navigation.

## Package requirements
- Valid IMS Common Cartridge 1.1 with the Canvas course_settings files (course_settings, module_meta, assignment_groups, rubrics, late_policy).
- Unique identifiers. Every manifest file exists, and every internal link resolves.
- Files are organized under web_resources/Module #/ using the file naming pattern. Banner, course card, and homepage button images go in web_resources/course_image/.
- tools/check_package.py runs the basic checks: zip integrity, manifest files present, balanced page HTML, no styled-link buttons outside the homepage, and no jump links.
