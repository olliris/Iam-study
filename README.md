# Asset Management Study Lab — IAM Certificate & Diploma

Independent study aid, version 1.0, December 2026. English-language content. Not affiliated with or endorsed by the IAM. All questions and examples are independently written, not official examination items; synthetic scenarios do not represent any employer's actual procedures or data.

## Open and publish

- `index.html` is a fully self-contained static website. Open it in a regular browser, or upload it as the root `index.html` of a **new** GitHub repository (suggested name `iam-study`). No build, server, dependencies or API keys are needed. Enable GitHub Pages from the repository's main branch/root. Do not overwrite the index in the TA or cafetier site. If you prefer a subsection of an existing site, place the file in a new `iam/` subdirectory and add a link from its homepage.
- `iam_study.json` is the structured source for integration in another quiz site: it includes `modules`, `lessons`, `case`, `questions`, `exams`, `glossary` and `sources`. Each question has a stable ID, module, optional lesson, level, four options, zero-based correct option index and explanation. The Certificate mode uses `level=Core`; Diploma includes all questions. The existing cafetier JavaScript schema was not changed; a mapping may be needed if importing into that engine.
- `lessons.txt`, `exercises.txt`, `extra.txt`, `build.py` and `index.template.html` are editable sources. Run `python build.py` to regenerate the JSON, then replace `__DATA__` in the HTML template with the JSON content (escape `</` as `<\/` before embedding). IDs depend on question ordering; avoid reordering existing rows if preserving progress.

## Features

12 modules; 70 compact lessons; 273 practice questions (117 core, 156 advanced); 12 worked case studies; 50 vocabulary flashcards. Some calculation questions are parameter variations of the same method. Certificate mocks sample 60 questions (20/10/10/10/10); Diploma mocks sample 70 (15 for M1, five for each other module). Scores use unrounded ratios: at least 65% overall and 50% in every module; Diploma distinction at 75% overall with every module passed. Exam timers continue against wall-clock time; on return to a timed exam, an expired exam is submitted. Practice feedback is immediate; exam feedback is delayed until submission. Progress, bookmarks and history are kept in localStorage. Export/import a JSON backup for moving devices. Data are local only; not synchronized across browsers/devices. Some browsers may restrict persistence when opening a local HTML file, so GitHub Pages or another normal HTTPS host is recommended.

## Learning approach

1. Study the applicable official syllabus topic and the lesson. Explain the concept without notes, then attempt the lesson questions.
2. Solve the worked module case before revealing the model answer. Recalculate financial and maintenance examples by hand.
3. Practise by module, then revisit incorrect and bookmarked questions. A score of 85–90% on familiar practice items is a study target, not a forecast of official exam results.
4. Use new scenarios and the original references to avoid memorizing answers. For Diploma, emphasize cross-functional judgment, financial appraisal, risk trade-offs, sustainability, change, suppliers and information governance. The IAM suggests about 150 hours for Certificate or 200 hours for Diploma depending on experience. This compact course is a revision framework and application workbook, not a claim to replace all of that study time or the complete official references.
5. The module numbers and topic references follow the published IAM detailed syllabus v2.0. Read the current IAM exam pages and recommended references before booking; the study aid incorporates newer 2024 asset management terminology where appropriate, and does not reproduce the paywalled ISO standards. Sources are linked in the app.

## Test scope

Checked data validity, unique IDs/questions, availability of required questions in each module and JavaScript syntax. A Chromium mobile-viewport test (390 px, page loaded via set_content, storage simulated because the environment blocked file/HTTPS navigation) verified dashboard, lessons, practice correction, both exam question counts, module threshold, Diploma distinction and history/state restoration without JavaScript errors. Actual deployment, iOS Safari storage and real browser persistence across reloads have not been verified. No changes were made to any existing repository.


## v2.0 — December 2026

58 additional detailed lessons, one for each numbered IAM syllabus topic, and 58 applied questions. Original progress IDs and localStorage key retained. New learners start in Diploma mode. Existing users retain their selected level. The independent mock exam does not model IAM's discretionary borderline moderation. Consult the official syllabus and current references.
