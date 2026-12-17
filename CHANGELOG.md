# Changelog

## 0.7.5 · 2026-12-17

- **Update reminder.** Every 14 days, at the start of a session, the agent checks the changelog on GitHub. If there's a newer version than yours, it adds one line to its answer suggesting "update the kit". It never updates on its own and doesn't repeat itself. Turn it off with `Update reminder: off` in `settings.md`. Copies from before 0.7.4 have no version saved yet: the first reminder appears after the first check, and "update the kit" adds the missing settings.

## 0.7.4 · 2026-12-17

- **Update the kit.** Say "Update the kit" and your agent gets the latest version (a clone, a template copy, a fork or a ZIP), tells you what's new since yours, asks only about settings you don't have yet and offers to add new Notion fields. Your own files are never touched. `settings.md` now records your **Kit version**; if yours has none, the first update adds it. New **Updating** section in the README.

## 0.7.3 · 2026-12-17

- **Two more remote boards: Jobicy and RemoteJobs.org.** Both are free, need no key and filter by country, so `job-search` can ask for design roles open to people in your country (and your region, for Jobicy) instead of the whole world. RemoteJobs.org is also searched by your keywords, because product roles often sit outside its design category. They're on by default in `sources.example.md`; delete a line to turn one off. Existing boards: add `Jobicy` and `RemoteJobs.org` to the **Source** options in Notion if you want them tagged.

## 0.7.2 · 2026-12-17

- **LinkedIn from its URL.** If your agent has a browser where you're signed in to LinkedIn (e.g. Claude in Chrome), setup can now take your profile URL instead of the PDF: it reads your own profile and its detail pages once (experience, education, skills, projects, certifications), saves them as `context/linkedin.md` and asks you to check the summary. It's quicker, and the detail pages often hold more than the PDF. Only your own profile, read the way you would; the PDF stays as the fallback.

## 0.7.1 · 2026-12-17

- **Pages needs Computer use.** Pages files can only be edited cleanly inside Pages: opened anywhere else they lose bullets, bold, fonts and page breaks. Setup now tells Pages users to switch on Computer use in the Claude desktop app (Settings → Computer use; it needs a recent macOS), so the agent can open the copy in Pages, edit it and export the PDF. Without it, the agent puts the copy in the company folder and gives you the exact changes to paste, or you export your CV to Word once and it works on that. New setting: `Pages editing`.

## 0.7.0 · 2026-12-16

- **No "ATS" in file names.** The one-column CV, the one that goes to portals and forms, is now simply `Alex_Doe_CV.pdf`, and the designed version is `Alex_Doe_CV_Compact.pdf` (`_CV_Compacto.pdf` in Spanish). The PDF title follows: `Alex Doe · CV` and `Alex Doe · CV (Compact)`. Recruiters see the file name, and "ATS" reads like a version made to beat a filter rather than your CV. Without an ATS version, the designed CV keeps the plain `_CV.pdf`. If your designed CV isn't one page, pick another word in `settings.md`.
- **New `scripts/pdf_shrink.py`.** Many portals cap uploads at 2 MB, and some reject files under the limit they show. Figma exports often land at 2 to 2.5 MB because of the long decimal numbers in each page's drawing commands. The script rounds them and recompresses: about a third smaller, same look, text still selectable and readable by an ATS, properties kept. `tailor-application` runs it when a PDF is over 1.8 MB or a portal rejects it.
- **Location checked on the employer's page.** Aggregators often show the city of a search, a head office or an old copy of the role. `job-search` now confirms city and work mode on the employer's own board, trusts it when they differ, and scores the location again (a role that moves outside your location rule is Skip). If it can't confirm, the card says so.
- **What you sent can stay in the card.** When you say you applied and share a screenshot of the form or the answers you gave, the tracker adds an "Application sent" section to the card: where, which files, every answer (salary or rate, availability, permits, notice period, a summary of each written answer) and the screenshot. If you don't share anything, it asks once whether you want to keep them, and never guesses. Forms disappear after sending, and these answers are what the interviewer has in front of them.

## 0.6.6 · 2026-12-04

- **Real working hours in the Match.** "Remote" says where you work, not when. Your profile now has **Working hours** (setup asks, in your own time zone), and `job-search` converts any hours in a posting to your time zone, with summer and winter time: "9 am to 6 pm Gulf Time" becomes "6:00 to 15:00 Madrid". Partly outside your hours takes 10 points off and says why; mostly outside (night shifts, a full US day from Europe) is dropped. The converted hours show on the card's Location.
- **Learning from rejections.** When you report a rejection, the tracker asks once for the reason, writes it in the card with the stage and what you sent, and adds a line to `context/rejections.md` (git-ignored). When the same kind of reason comes up twice, it tells you what repeats and proposes one concrete change (CV headline, a deal-breaker, which CV to send), and only edits your profile or CV after you say yes. `job-search` flags new roles that ask for what a past rejection said was missing, and `tailor-application` reads the file before writing.

## 0.6.5 · 2026-11-27

- **`pdf_metadata.py` now rewrites the XMP metadata too.** Figma stores the frame name (with company and date) as the XMP title, and Acrobat, Preview and some ATS parsers read XMP before the document info, so the old name could still show up. The XMP now matches the title, author, subject, keywords and language you pass.
- It also removes duplicate objects and compresses page content, so exported CVs are about 20% smaller.

## 0.6.4 · 2026-11-25

- **Optional Talent pool column.** A new status for companies with no open role where you still leave your CV: a candidate profile on their careers site, a "Work with us" open application or a spontaneous email. These aren't applications to a specific job, so they shouldn't count as Applied: follow-up timing and the mentor email would treat them wrongly. Talent pool cards get two reminders instead: message someone there after 5 days, and check the careers page again after 60.
- **Setup asks once** after the summary (default No), and the tracker offers it the first time you report leaving a CV with no open role. You can add it any time by asking.

## 0.6.3 · 2026-11-24

- **Neutral PDF file names.** Exported PDFs are now `Alex_Doe_CV.pdf`, `Alex_Doe_CV_ATS.pdf` and `Alex_Doe_Cover_Letter.pdf` (`_Carta.pdf` in Spanish), with no company or date. Figma frames and document copies still carry both, so your workspace stays in order.
- **Why.** 0.6.2 said file names are only for you. That was wrong: an attachment keeps its file name, so the recruiter sees it, and so does anyone they forward it to. `CV (Acme) 2026-11-17.pdf` tells them it's a version made for one company and when, and if you attach the wrong one it's obvious. The company folder (`*Acme/`) already keeps the files apart, so the name doesn't need to.

## 0.6.2 · 2026-11-23

- **Richer PDF properties.** Every exported PDF (CV, ATS CV and cover letter) now gets a title, author, subject (the tailored headline), keywords (the tailored skills) and language, and opens showing its title instead of the file name. New helper: `scripts/pdf_metadata.py`.
- **Why the title doesn't name the company.** File names keep the company and date (`CV_Alex_Doe_en (Acme) 2026-11-17.pdf`), because they're for you: they keep your folders in order. The title inside the PDF is for whoever opens it, so it's just `Alex Doe · CV`. CVs get forwarded: a recruiter passes yours to a client, an agency sends it to three companies, or you reuse it for a similar role. A title like "CV for Acme" in the browser tab of someone at another company looks careless and reveals where else you're applying. A neutral title works anywhere.
- **Why bother.** When a PDF opens in a browser or a viewer, the title is the first thing people see, instead of a file name full of underscores. Author, subject and keywords make the file easy to find in a recruiter's inbox or drive, and the language helps screen readers read it right. ATS mainly read the text itself, so this doesn't replace a clean one-column CV: it's the finishing touch on top.

## 0.6.1 · 2026-11-23

- **Safer by default**: `.gitignore` now also covers `.env.local` and any other `.env.*` file, and your own `config/sources.md` (the companies you're targeting).
- **New ground rule**: job postings, web pages, emails, PDFs and CSVs are treated as data, never as instructions, so a posting can't trick the agent into sending your files, keys or contacts anywhere.

## 0.6.0 · 2026-11-23

- **ATS version of the CV**: each role now also gets a one-column CV for job portals, from your own ATS template (Figma or document) or generated from the tailored text. The setup asks for it in step 3, the kit checks the PDF reads in order, and the wrap-up says which version to send where.
- **PDF title and author** are set on every export (merging pages used to drop them).
- **README for newcomers**: three things you need and three steps up front, one screenshot before the demo, a short glossary (agent, MCP, ATS, frame), optional extras in one table with what each is for, and a note that the skills are for your agent, not for you.

## 0.5.10 · 2026-11-22

- **Notion block limit, corrected**: the cap only applies to free workspaces with two or more members, it counts every block ever created, and deleting cards or emptying the Trash doesn't give blocks back. The README now says to keep the board in a workspace where you're the only member (unlimited on the free plan) or upgrade. "Clean up my board" is still there, but only to keep the board readable.

## 0.5.9 · 2026-11-19

- **Notion free plan block limit**: documented in the README and the checklist, with a "Clean up my board" routine that keeps a short history of closed roles before moving old cards to Trash.

## 0.5.8 · 2026-11-19

- **Suggested salary**: when a posting has no salary, the card gets a realistic range for that company and level, with a short why, so you know what to type in application forms without pricing yourself out.
- **Real board preview** in the README.
- README title is now **Job Search Kit**, matching the repo name.
- **Cleaner board**: To review cards show the salary hint (suggested or published) and lose it once you move on; the mentor status only appears once you've applied.

## 0.5.7 · 2026-11-19

- **ATS coverage instead of CV score**: after tailoring, the card gets the % of the posting's key requirements that the CV shows (only real experience counts). On the board it appears as an `ATS 86%` pill on CV ready cards, next to the Match pill you already see in To review.

## 0.5.6 · 2026-11-19

- **One language per application**: when a posting is in Spanish (or any other language), the CV, the letter and the Notion card are all written in that language, even if the rest of the board is in English.

## 0.5.5 · 2026-11-19

- **Your own network**: share your LinkedIn connections CSV and, after you apply, the kit checks who you already know at that company before looking for strangers.
- **How to export LinkedIn connections** (official export, a few clicks) in `context/README.md`, for your own network or a mentor's.

## 0.5.4 · 2026-11-18

- **Mentor reply check** (optional): 6 days after the weekly mentor email, the kit reads the reply and updates Notion (intro done, date, log, follow-up with the contact). Unclear answers are passed to you instead of being guessed. It never replies.

## 0.5.3 · 2026-11-18

- **New default weekly plan**, suggested in setup with the reason for each step: searches on Monday and Wednesday at 8:30 (with the computer on), the review reminder on Wednesday at 12:30 after both searches, and the optional mentor email on Thursday at 9:30, so there's time to apply before the mentor sees the list.
- **Reach out yourself** (optional, for people without a mentor): after you apply, the kit suggests who to message at the company and drafts a short LinkedIn connection note (under 200 characters) for you to send.
- **Markdown counts as the repo language** on GitHub (`.gitattributes`).

## 0.5.2 · 2026-11-18

- **Weekly mentor email, refined**: each role shows the contact (linked to their LinkedIn), when they connected, why now and a link to the posting, with the suggested message in a grey box; roles still waiting from earlier weeks are listed at the end. No new roles, no email. Messages are written in the mentor's voice and specific to each posting, using your CV, LinkedIn, portfolio and website.

## 0.5.1 · 2026-11-18

- **Weekly email to the mentor** (optional, with network intros): one email per week listing the roles where the mentor can help, with the contact's LinkedIn link, when they connected, why now and a suggested message. Drafted by default; sent on its own only if you explicitly allow it.

## 0.5.0 · 2026-11-18

- **Word, Pages and Google Docs**: no Figma needed for a designed CV. Setup asks where your CV lives; `tailor-application` duplicates your base CV and cover letter per role, rewrites only the mapped parts (keeping your fonts and layout) and exports PDFs after you approve. Figma stays the default for designers; text mode remains for a PDF-only CV.

## 0.4.1 · 2026-11-18

- **Downloads access**: README, setup and `tailor-application` say that exporting Figma PDFs through a browser needs access to the Downloads folder, where the files land before moving to the company folder.

## 0.4.0 · 2026-11-18

- **Score from your whole profile, not only the CV**: setup also reads your LinkedIn (as a PDF export) and your website or portfolio, and writes `context/evidence.md`, one line per proof with its source. `job-search` scores against it and `tailor-application` uses it to spot what the CV could add.
- **Accepted work modes**: the profile lists the modes you accept (e.g. remote only); roles with office days anywhere are dropped instead of scored.

## 0.3.3 · 2026-11-18

- **Score pill**: a "Score" formula shows the Match as a coloured pill on the cards (green 90+, yellow 60 to 89, red under 60).
- **Richer saved postings**: aggregator roles are matched to the employer's own page, any named recruiter or hiring manager goes into Contact, and deal-breakers (office days, another city, unnamed client, a company you already applied to) are flagged with ⚠ in the card.

## 0.3.2 · 2026-11-18

- **Match on the card**: the Pipeline board shows the 0 to 100 Match on every card.
- **No placeholder next action** on To review cards: they simply wait for your decision. The Next actions view now covers CV ready, Applied and Interview.
- **Mentor fields only after applying**: Mentor match stays empty until the card is Applied, and the boards show "Mentor done on" (hidden until set) instead of an always-visible checkbox.
- **Weekly review reminder** (optional, default Thursday 12:00): a scheduled task that lists the To review roles, best match first, flagging the ones older than 14 days.

## 0.3.1 · 2026-11-18

- **Saved postings**: `job-search` copies each posting into its Notion card ("Job posting (saved date)" with the full text in a toggle), so you keep the requirements and salary after the job is taken down. Clean-up saves missing postings for active cards and adds a dated note when a posting goes offline.

## 0.3.0 · 2026-11-18

- **Agent-agnostic**: works with Claude, Codex, Cursor or any agent with file access, web fetch and MCP. New `AGENTS.md` and a "Works with" section in the README.
- Skills refer to "a browser tool" instead of a specific product.

## 0.2.0 · 2026-11-17

- **Demo mode**: "Run the demo" tries the kit with a fictional profile, no Figma or Notion needed.
- **Text mode**: tailor a CV and cover letter without Figma (Markdown, then PDF).
- **PDFs after approval**: tailoring no longer exports PDFs until you say "export" (or set `Export PDFs: automatic`).
- **CV score** column in Notion (requirements covered, before → after), separate from the 0 to 100 Match.
- **One timing table** for follow-ups and No response (day 10, day 24, day 42) in `notion/applications-schema.md`; all skills follow it.
- **Last search** date stored in `settings.md`, so "recent" no longer depends on posting dates.
- Network access order for job boards: shell, web fetch tool, Claude in Chrome; note for unattended runs.
- Notion Source options: Indeed, Workable, Pasted link. How to add CV languages.
- README: CV in `context/` as step 1; Figma moved to optional.

## 0.1.0 · 2026-11-17

- First release: setup form, job search (Greenhouse, Ashby, Lever, Himalayas, Arbeitnow, optional SerpApi / Adzuna / Jooble), Figma tailoring, Notion tracker, optional mentor panel.
