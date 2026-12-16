# Study Hub

A Vietnamese, responsive study application for Gemini-generated question banks. Static site, no API keys required.

## Run locally
```sh
python3 -m http.server 8000 --directory public
```
Open http://localhost:8000. Vercel serves the `public` directory.

## Import
Open Nhập câu hỏi and choose JSON, Markdown or TXT. JSON is preferred. Use the template or prompt provided in the app. Each question needs a question, four options, and one answer (A–D or 0–3). Optional: chapter, difficulty, topic, explanation, analysis (four strings), source, trap, takeaway, knowledgeIds. IDs should be stable. See the app's template. Markdown supports numbered question headings, A–D options, and “Đáp án: A” on each question, with optional explanations and source.

The initial six questions are illustrative and based on the user's outline. Replace them by importing the actual question bank. Imported content and attempts remain in localStorage on the current browser. Use full backup export and restore to transfer to another device. The site is accessible from anywhere but there is no automatic account sync.

## Test
```sh
node --test tests/*.test.cjs
```

For a shared bank accessible on every device, publish validated, authorized questions in `public/bank.json` using the same schema. Its questions are merged by stable ID with local imports. This GitHub repository is public, so only publish content permitted for public distribution.

## Chapter I bank (2026-12-16)
100 supplied Gemini questions, normalized, with 25 answers per letter. Explanations and source topic locations are provided throughout, with selected specific option analyses and corrected source issues. Difficulty is estimated from each stem. The companion chapter overview is available in the question bank. The 2021 textbook's printed pages and actual PowerPoint slide numbers are cited; source files are not redistributed. The generated bank is public and loaded automatically.

## Source excerpts
Each published Chapter I question links to curated passages in `public/sources.json`. The app displays the relevant textbook paragraphs with printed page references and associated slide text after a response is checked, in exam results, and when reviewing the question bank. The passages are transcribed from the user-provided scans, with typographic normalization and a clearly separated explanatory note. The source PDF and PPTX themselves are not published.

## Original lecture slide images
The app displays full-slide 1600 × 900 WebP renders from the supplied PowerPoint, numbered from the cover. Clicking the image opens the full-size render in a new tab; the text transcript remains available in a collapsible section. The 18 images in `public/slides` correspond to the current Chapter I source references; the full original deck is not published.

## Chapter II bank (2026-12-16)
100 additional supplied questions (C2-Q101–C2-Q200), preserving the original global numbering. All answers were originally A; they have been rebalanced to 25 of each letter. Page references use the actual printed page labels (33–71), not the inaccurate ranges in the input. The Chapter II source cards distinguish study syntheses from verbatim quotations and link to 46 original lecture slides, including slide 94 already used in Chapter I. Images rendered from the supplied PPTX are available inline; the new 45 renders are 1280 × 720. Historical ambiguities in questions 176 and 183 were corrected, as well as question 186's unverified attribution.

## Chapter III bank (2026-12-16)
100 questions (C3-Q201–C3-Q300), 25 correct answers per letter. Study summaries are labeled as paraphrases and cite the textbook's printed pages 74–122; 36 original slide references, including previously published slide 162. Added 35 full-slide WebP renders. Corrected question 211 (two-headed analogy attribution), 261 (1919 rights), 273 (unlocated image replaced by grounded situation), 275 (date of interview), and explanation 253 (inconsistent option letters).

## Chapter IV bank (2026-12-16)
100 supplied questions (301–400), balanced answers, 21 study source topics with 40 original slide images. Corrected the count of Party principles (8) and cadre work requirements (8); replaced unverified image or event attributions with source-grounded questions. Textbook citations use printed pages 123–168.

## Chapter VI bank (2026-12-16)
100 supplied questions (501–600), balanced answers, 25 source topics, 49 original slide images. Corrected a conflation of the political relationship and cultural front; replaced unverified image and event attributions with conceptual questions. Printed textbook pages 205–264. 

## Chapter V bank (2026-12-16)
100 supplied questions (401–500), balanced answers, 23 source topics, 53 original slide images. Corrected three Mặt trận principles and section III.3; replaced unverified image and quote attribution questions. All six chapters are now complete: 600 questions and 240 slide images.

## Multi-course workspace
Study Hub now opens to a course library, with the published 600-question TTHCM bank and an empty Python for Data Science / AI course with editable provisional topics. Create any number of local subjects and up to 99 numbered topics per subject. Import question banks independently, including Python code fenced in Markdown or JSON. Each course has its own bank, attempts, bookmarked questions, sessions and active quiz. The v1 single-course state migrates to TTHCM; local storage excludes published question duplicates. Export/restore per-course or whole-workspace JSON backups. New courses and imported data remain local to the device; there is no server account synchronization or code execution. Published content remains shared via Vercel.

## CO3135 study guide
Nine sessions now follow the supplied Session 01–09 lecture PDFs (520 slide pages). The Vietnamese study guide provides 56 grouped explanations with slide ranges, explanatory examples and common traps. Original PDFs are not republished. The 2025 syllabus lists six formal chapters; newer lecture PDFs provide the nine-session study layout. No Python question bank is published yet. Existing customized or populated local topic lists are preserved.

## CO3135 practice bank
900 generated practice questions (100 per lecture), with balanced answer positions, source-range references to the study guide, conceptual cases and parameterized code/calculation variants. These are original practice items, not official exam questions; the source ranges identify related study-guide topics and are not individually validated quotations. Chapter JSON files are loaded via a manifest. Rebuild deterministically with `python scripts/build_python_bank.py`. Published content is separate from local data.

## Study Hub 3: interface redesign
Original light/dark learning-workspace design; study-flow patterns informed by Quizlet Learn/Test (feedback vs exam), Khan Academy unit progress, and Moodle question navigation. Course overview uses chapter rows with direct practice/notes actions; quiz has explicit check/skip/next, separate feedback, sticky actions, accessible answer states and question navigator. Bank filters include chapter, difficulty, and study status. Results filter incorrect, blank, correct, and marked answers. Mobile navigation uses a dismissible drawer. Existing storage keys and published question IDs are unchanged.

## Formula rendering
Question stems, options, explanation, traps, and course notes accept inline LaTeX (\( ... \) or $...$) and display LaTeX (\[ ... \] or $$...$$). Python bank uses conservative presentation-only conversion of common plain-text formulas and numeric options, while fenced and inline code is protected. Published formulas render native MathML with a small generated cache, without relying on a CDN. Additional imported LaTeX uses KaTeX's pinned browser distribution when available; invalid or unsupported syntax remains visible as text. Regenerate the cache after changing the bank using `npm install --no-save katex` then `node scripts/build_math_cache.mjs`. No question IDs, answer indexes, or stored progress are changed.
