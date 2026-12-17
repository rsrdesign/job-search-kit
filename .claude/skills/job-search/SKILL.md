---
name: job-search
description: Finds and filters roles for the user from company job boards (Greenhouse, Ashby, Lever), remote boards (Himalayas, Arbeitnow, Jobicy, RemoteJobs.org), optional city search (SerpApi, Adzuna, Jooble) and links they paste, scores the match 0 to 100 against config/profile.md, adds the good ones to Notion as To review and cleans up stale applications.
---

# Job search

Requires `config/profile.md`, `config/settings.md` and `config/sources.md`. If missing, run `job-kit-setup`.

Every fact about a job comes from what the source returned. If the posting doesn't say it, write "Not stated". Never invent salary, work mode, seniority or company facts.

## 1. Collect

"Recent" = posted since **Last search** in `config/settings.md`. If it is empty, use the last 7 days. At the end of every run, write today's date and time there.

Run every source that is configured in `sources.md` / `.env`. If one fails, note it in one line and carry on.

**How to reach the APIs**, in this order:
1. Shell (`curl` / Python). Works on your own computer.
2. Your web fetch tool (e.g. WebFetch). Works in cloud sessions where the shell has no internet.
3. A browser tool (e.g. Claude in Chrome): open a page on that host (e.g. `/robots.txt`) and call `fetch` with a relative path in the page.

Scheduled or unattended runs can't answer permission prompts: pre-approve the job board domains for your fetch tool, or make sure a browser tool is connected, otherwise the run stops at the first prompt. Say so in the result if a source was skipped for this reason.

1. **Company job boards** (no key), for each company in `sources.md`:
   - Greenhouse US: `https://boards-api.greenhouse.io/v1/boards/<token>/jobs` · EU: `https://boards-api.eu.greenhouse.io/v1/boards/<token>/jobs`. Details: `.../jobs/<id>?content=true`.
   - Ashby: `https://api.ashbyhq.com/posting-api/job-board/<token>` (returns `jobs[]` with `title`, `location`, `isRemote`, `workplaceType`, `publishedAt`, `jobUrl`, `descriptionPlain`). Skip jobs where `isListed` is false.
   - Lever: `https://api.lever.co/v0/postings/<token>?mode=json` (EU: `api.eu.lever.co`). Fields: `text` (title), `categories.location`, `workplaceType`, `createdAt` (ms), `hostedUrl`, `descriptionPlain`.
   - Keep titles that match the target roles and keywords.
2. **Remote job boards** (no key), filtered by the keywords in `sources.md`:
   - Himalayas: `https://himalayas.app/jobs/api` (paginate with `nextCursor`). Use `title`, `companyName`, `locationRestrictions`, `minSalary`/`maxSalary`/`currency`, `pubDate`, `applicationLink`.
   - Arbeitnow: `https://www.arbeitnow.com/api/job-board-api` (Europe). Use `title`, `company_name`, `location`, `remote`, `created_at`, `url`.
   - Jobicy: `https://jobicy.com/api/jobs?industry=web-app-design&geo=<geo>&count=100` (Web, UI & UX Design; paginate with `nextCursor`, same filters). Repeat with `industry=design-multimedia` (Creative & Design) for brand and visual roles, and `industry=management` (Product & Operations) only if the target roles include product. `geo` is the user's country slug (e.g. `spain`), then a second call with their region (`europe` or `emea`) and `anywhere`. If a slug returns nothing, check `?get=locations` or `?get=industries`. Use `jobTitle`, `companyName`, `jobGeo`, `jobType`, `jobLevel`, `salaryMin`/`salaryMax`/`salaryCurrency`, `pubDate`, `url`. At most one run per hour.
   - RemoteJobs.org: `https://remotejobs.org/api/v1/jobs?category=design&country=<ISO>&limit=50` (two-letter code, e.g. `ES`; page with `offset`). Add a call with `q=<keyword>` and no category for each keyword in `sources.md`, because product roles are often filed under `product-management` or `general`. Use `title`, `company.name`, `applicant_location_requirements`, `location_eligibility`, `salary_min`/`salary_max`/`salary_currency`/`salary_period`, `posted_at`, `url`. Listings appear about 72 hours after they go live; limit 200 requests an hour.
   - Both boards ask you to keep their link on the listing: put their job URL in the card's **Link**, and the employer's own page in the notes once you find it.
   - Drop roles whose location restrictions exclude the user's country.
3. **City search engines** (optional, only if the key exists in `.env`; never print keys):
   - SerpApi (Google Jobs): `https://serpapi.com/search.json?engine=google_jobs&q=<query>&location=<location>&hl=<hl>&gl=<gl>&api_key=$SERPAPI_KEY`
   - Adzuna: `https://api.adzuna.com/v1/api/jobs/<country>/search/1?app_id=$ADZUNA_APP_ID&app_key=$ADZUNA_APP_KEY&what=<query>&where=<city>`
   - Jooble: `POST https://jooble.org/api/$JOOBLE_KEY` with `{"keywords": "<query>", "location": "<city>"}`
4. **Pasted links** (LinkedIn, Indeed, Workable, career pages): read the page; if it blocks bots, open it with a browser tool (e.g. Claude in Chrome) or ask the user to paste the text. Do not scrape LinkedIn search results.

## 2. Deduplicate

- Same role in two sources counts once (the employer's own page wins).
- Skip roles already in Notion (same link, or same company + role).
- If the company already has a folder in the applications folder, flag it "already in touch".

## 3. Filter and score (0 to 100)

Drop outright: excluded roles, wrong seniority, locations the user can't work from, work modes outside **Accepted work modes** in `profile.md`, deal-breakers. A posting that asks for office days, "first months in the office" or a relocation is hybrid or on-site, even if it is tagged remote.

**Real working hours.** "Remote" says where you work, not when. If the posting gives hours, core hours, a required overlap or a time zone ("9 am to 6 pm Gulf Time", "4 hours overlap with EST", "US hours"), convert them to the user's time zone (`profile.md` → Location, using the offset that applies on today's date, so summer and winter time are right) and compare with **Working hours** in `profile.md`:

- Inside the user's hours, or flexible with a short overlap that fits → no change.
- Partly outside (an early start, a late finish, more than 2 hours off) → take 10 points off "Location and work mode", and put both times in the verdict: "9:00 to 18:00 GMT+4 = 6:00 to 15:00 Madrid".
- Mostly outside (night shifts, a full US day from Europe with no flexibility) → drop, like a work mode the user doesn't accept.
- Not stated → no change, and say "Hours not stated" in the verdict only if the company sits in a time zone 3 or more hours away.

Write the converted hours in the card's **Location** field too, so they show on the board ("Remote · 6:00 to 15:00 Madrid").

**Past rejections.** If `context/rejections.md` exists, read it. When a role asks for the same thing a past rejection said was missing (for example "deep data visualisation in B2B desktop tools"), take it into account in the skills score and say so in the verdict: "Similar to the Acme rejection: they wanted data visualisation". Companies that rejected the user in the last 6 months get a "rejected on <date>" flag, like the ones in `context/closed-applications.md`.

| Criterion | Weight |
|---|---|
| Role and specialism match target roles | 30 |
| Skills asked ⊂ skills the user can prove (`context/evidence.md`, `profile.md`, `context/`: CV, LinkedIn and portfolio together, not only the CV) | 25 |
| Location and work mode compatible | 20 |
| Seniority | 10 |
| Salary (≥ floor or not stated = 15; a bit under = 8; far under = 0) | 15 |

If you only saw title, location and salary (aggregators), label it "preliminary match".

Verdict: **≥ 75 Apply · 55 to 74 Consider · < 55 Skip**, with one line of why, quoting the posting.

## 4. Output

1. Table of Apply and Consider roles, best first: #, match, role, company, location, mode, salary as published, type, source, link.
2. One line with how many were skipped and why, grouped ("6 US-only, 3 junior").
3. Create each Apply / Consider role in Notion: Application `Company · Role`, Company, Role, Status "To review", Match (0 to 100), Type, Work mode (or "Not stated"), Location, Salary, Source, Job link, Posted. Leave Next action, Next action date and the Mentor fields empty: a To review card is waiting for the user's decision, and the mentor check only starts once they apply. The Match shows on the card. Put the one-line verdict inside the card. If the posting has no salary, write "Not stated" (in the posting's language) in Salary and fill **Suggested salary**: a realistic gross yearly range for that company type (multinational, product company, startup, consultancy, agency), size and level, with a short why. Not too high so the user isn't filtered out, never below the minimum salary in `profile.md`; if the market for that role is below that minimum, say so in the why. Write the card text in the language of the posting (Spanish posting → Spanish card), keeping property names and select options as they are.
4. **Save the posting inside the card**, so it survives when the job is taken down. At the end of the card body add `## Job posting (saved YYYY-MM-DD)` with one line (source, date, location, work mode, salary) and a toggle "Full posting text" holding the posting in its original language: about the role, responsibilities, requirements, nice to have, hiring process, salary and benefits, about the company. Take it from the employer's page (Greenhouse with `?content=true`, Ashby, Lever, Workable), and when the role came from an aggregator (JobLeads, Jooble, Jobijoba, trabajo.org…) look for the same role on the employer's board and put that link in **Job link**. If the fetch tool can't reach the page and a browser tool is available, open it there and read the page text. If you only have an aggregator snippet, save what there is and say the posting is incomplete.
   - **Check the location on the employer's own page.** Aggregators often show the city of a search, a head office or an old copy of the role. If the employer's board says another city or work mode, trust the employer, correct Location and Work mode, and score the location again: a role that moves outside the user's location rule is Skip, not Consider. If you can't reach the employer's page, add a "⚠ Location from an aggregator, not confirmed" line.
   - Copy any person named in the posting (recruiter, talent partner, hiring manager, email) into **Contact**: it is what the user needs to write to someone if the posting disappears.
   - Add a "⚠" line under the toggle for anything that could rule the role out: office days or another city, a junior range, a recruiter posting for an unnamed client, or a company the user already applied to (check closed cards and `context/closed-applications.md`, if it exists).
   - If the posting is already gone, don't create the card (or, during clean-up, move it to Discarded with a dated note).
5. End by asking which ones to prepare. Do not tailor or send anything until the user picks.

## 5. Clean-up (every run)

- Apply the timing table in section 3 of `notion/applications-schema.md` to every active card.
- To review / CV ready whose posting no longer exists → "Discarded", with a dated note in the card ("Posting no longer online on YYYY-MM-DD"). The saved posting text stays in the card.
- Active cards with a Job link but no saved posting: save it now (step 4 above) while it is still online.
- Never delete cards. Mention the changes in one line.
- Update **Last search** in `settings.md`.
