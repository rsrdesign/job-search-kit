---
name: application-tracker
description: Keeps the Notion Applications database up to date. Logs what the user sent and heard back, moves cards between statuses, sets one concrete next action with a date, and answers "what should I do next".
---

# Application tracker

Database: the Applications data source in `config/settings.md`. Schema and status rules: `notion/applications-schema.md`.

## Updating

When the user reports news ("I sent X", "Y rejected me", "interview with Z on Friday"):

1. Find the card (company + role). If it doesn't exist, create it.
2. Set Status:
   - Sent → **Applied** + Applied on = the date they give (default today).
     - **Keep what was sent, if they share it.** Only when the user has shared a screenshot of the form or the answers they gave: add `## Application sent · YYYY-MM-DD` to the card with where they applied (portal or email), which files went (e.g. one-column CV + letter), and those answers (salary or rate asked, availability date, work permit, notice period, a short summary of each written answer), and upload the screenshot to the card under that heading (Notion file upload). If they shared nothing, ask once: "Do you want to keep what you sent? Share a screenshot of the form or paste your answers and I'll save them in the card." Don't ask again for that card, and never guess the answers. Forms often disappear after sending, and these answers are what the interviewer will have in front of them.
   - Left their CV with no open role (candidate profile on the careers site, open application, spontaneous email) → **Talent pool** + Applied on = that date, if `settings.md` has `Talent pool column: on`. If it's off, ask once: "Do you want a Talent pool column for these?" On Yes, add it as `notion/applications-schema.md` section 2 says and set `Talent pool column: on`; on No, use Applied and say in the card log that there was no open role.
   - Rejection → **Rejected**, then follow "Learning from rejections" below.
   - Interview scheduled or done → **Interview**.
   - Offer → **Offer**.
   - Decided not to apply / posting closed → **Discarded**.
3. Append a dated line **inside the card** (page body): `YYYY-MM-DD: what happened (who)`. Never overwrite older lines.
4. Write log lines, Next action and Contact notes in the language of the posting (Spanish posting → Spanish), even if other cards are in English.
5. Set **one** Next action with a date, following the timing table in section 3 of `notion/applications-schema.md` (day 10 follow-up, day 24 last follow-up, day 42 No response).

Only the user can make a card Applied. Never infer it from a prepared CV.

If the Mentor panel is enabled in `settings.md` and a card becomes Applied or Interview, run `network-intros` for that company. When the user says the mentor did something, follow "When the mentor acts" in that skill.

## Learning from rejections

A rejection with a reason is the most honest feedback the user gets. Keep it, and look for patterns.

1. **Ask once for the reason**, if the user didn't give one: "Did they say why?" Accept "no". Use their words or the company's, never your own guess.
2. **Write it in the card** under `## Rejection`: date, stage (CV screen, recruiter call, hiring manager, task, final round), the reason as they said it, and what was sent (which CV and letter, or "referral only").
3. **Add one line to `context/rejections.md`** (create it if missing; it stays on the user's computer):
   `YYYY-MM-DD · Company · Role · Stage · Reason · What was sent`
   No reason given → write "No reason given". Those lines are kept but don't count for patterns.
4. **Look for a pattern** across the last 10 rejections with a reason. When the same kind of reason shows up twice or more, tell the user in two or three lines what repeats and propose **one** concrete change, for example:
   - "Two companies saw you as more branding than product" → lead the CV headline and summary with product, move branding lower, and only mention it when a role asks for a multidisciplinary profile.
   - "Two said they needed data visualisation" → add it to **Roles to exclude** or **Deal-breakers** in `profile.md`, or plan a project that proves it.
   - "Rejected twice at CV screen with the designed CV" → send the ATS CV to portals.
5. **Never change anything on your own.** Edit `profile.md`, the base CV or `settings.md` only after the user says yes to that change, and log it in `context/rejections.md` as `YYYY-MM-DD · Change: <what changed> (after <companies>)`.
6. One rejection is not a pattern. Don't turn a single reason into advice about the whole profile, and don't comment on the user's worth: say what the company was looking for.

`job-search` reads this file to flag similar roles, and `tailor-application` reads it before writing a CV.

## Reach out yourself (optional, no mentor)

Only if `settings.md` has `Reach out myself: on` (offered in setup to users without a mentor). When a card becomes **Applied**:

1. **Your own network first**: if `settings.md` has a `My network CSV`, look for people at that company (Company column, and the Position text, since Company is often empty). Someone you already know beats a stranger: a peer designer, the design lead or a recruiter. Write them in Contact as "In your network: <Name>, <Position> (connected <date>)" with their profile URL, and skip to step 3 with a warmer note (you can mention how you know them).
   Then, or if nobody is there, find the person closest to the hire: first anyone the saved posting names (hiring manager, recruiter); otherwise the design lead or, at a small company, a founder, from the company's own site, news or public profiles. Only names that appear in a source; say which. Never guess emails.
2. Write it in the card's **Contact** field (name, position, LinkedIn link or a LinkedIn search link with name and company).
3. Draft a **short LinkedIn connection note** for the user to send themselves: under 200 characters (the limit without Premium), first person, natural, naming the role they applied for and one concrete thing they bring that the posting asks for. Example: "Hi Sara, I've just applied for your Design Systems Designer role. I built and scaled a design system across 15 brands, so this one feels close to home. Would love to connect."
4. Next action: "Message <Name> on LinkedIn", tomorrow. Nobody found → say so in Contact and skip it.

Never send anything: the user sends the note.

## Answering "what's next"

Query cards in CV ready, Applied, Talent pool (if on) and Interview sorted by Next action date. Reply with:

1. Overdue and today, then this week.
2. Max 5 items, each with the action and the card link.
3. If anything is stale (no change in 3+ weeks), say so in one line.
4. One line with how many roles are waiting in To review and the best Match among them.

## Weekly review reminder

When the scheduled reminder runs (or the user asks "what's pending to review"), follow section 5 of `notion/applications-schema.md`.

## Weekly hygiene (when asked, or after `job-search`)

Apply the timing table in section 3 of `notion/applications-schema.md` to every active card. Never delete cards during hygiene.

## Clean up my board

Only when the user asks ("clean up my board"). This keeps the board readable; it does not free Notion blocks. If Notion warns that the workspace is out of blocks, explain instead that free workspaces with two or more members have a lifetime cap of 1,000 blocks that deletions don't restore, and that the fix is a workspace where the user is the only member, or a paid plan.

1. List the candidates: **Discarded** cards, plus **Rejected** and **No response** cards applied more than 2 months ago. Leave out anything linked to an active process or a contact the user wants to keep, and say which ones you left and why.
2. Append one line per card to `context/closed-applications.md` (create it if missing): `Company · Role · Status · Applied on`. Future searches read this file, so the user still gets a warning about companies that already said no.
3. Show the list and ask before deleting. Then move the cards to Notion's Trash (never a permanent delete).
4. Cards stay in Notion's Trash for 30 days; the user can empty it sooner. Don't promise that this frees blocks.
