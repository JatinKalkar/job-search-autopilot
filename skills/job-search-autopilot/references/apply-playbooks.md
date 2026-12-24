# Apply playbooks

How to carry an application through on the platforms that come up most. The rules in SKILL.md
apply on every one of them: stated facts only (profile, answer bank, CV), no accounts or passwords, no bot-check bypasses,
no double applications, untick "follow company", confirm success before logging Applied.

## Contents

1. The three-routes rule
2. General browser technique
3. Indeed Apply (SmartApply)
4. LinkedIn Easy Apply
5. Naukri
6. foundit
7. Workable, Greenhouse, Lever, Ashby forms
8. Custom company forms (Zoho Recruit, Workday, others)
   - 8a. Workday, step by step
9. Email applications (draft only)
10. Recruiter chat-style screeners
11. When to stop and log Not applied

---

## 1. The three-routes rule

Before writing Not applied, try at least three genuinely different routes:

1. The board's native apply (Indeed Apply, Easy Apply, Naukri Apply, Workable form).
2. The employer's own careers page or ATS posting for the same job.
3. The same job on another board that has a native apply (search title + company on Indeed with
   the right country code, on LinkedIn, or on the national board).
4. An email address on the posting: draft the application (section 9).

Write which routes you tried and how each failed in the Notes, for example: "Naukri: company-site
redirect only; careers page: Workday account required; Indeed: not listed".

## 2. General browser technique

- **Open links by reading them.** Read an Apply link's `href` (find, read_page) and open it with
  navigate. Browser panes often block new tabs opened by clicks.
- **Screenshot before clicking by coordinates.** Layouts shift after every step.
- **Off-screen buttons.** Scroll the dialog, use `scroll_to` with the element ref, or set the
  viewport to about 1024×900 for long modal forms. Reset it afterwards.
- **Real typing for stubborn fields.** Some forms ignore programmatic values, or keep a red "This
  field is required" under a field that looks filled (seen on Workable). Click in and type, then
  check the message has gone before calling the form ready.
- **Target fields by ID, not by position.** Long forms scroll and redraw between clicks, so text can
  land in the wrong box. Focus and select the field by its `id` with `javascript_tool`, type, then
  read back every value on the page before moving on.
- **Reopened or empty form.** Refill it at once (`references/unfinished-work.md`).
- **Covered buttons.** If a cookie banner or overlay covers the button you need and offers no
  Reject or Necessary-only option, don't accept it. Click the covered button with
  `javascript_tool` (`document.querySelector('<selector>').click()`).
- **Mid-form navigation.** If the pane navigates away, nothing was submitted. Restart the flow once
  or twice before giving up.
- **Typing stops registering.** Stop that application, log it with the step it failed at, move on.

## 3. Indeed Apply (SmartApply)

1. Open the job page (the `to.indeed.com` short link or the Indeed job URL).
2. Read the Apply link `href` (usually `smartapply.indeed.com/...`) and navigate to it.
3. Contact info: confirm it matches the profile.
4. Location and work-authorisation questions: answer from the profile's authorisation table.
5. Resume: choose the one the profile maps to this kind of role.
6. Screening questions: profile facts only; skip optional unknowns.
7. If Indeed warns "you may not meet these requirements" because of a true answer, Apply anyway is
   fine. Never change an answer to make the warning go away.
8. Review, then Submit your application. Confirm the "application submitted" page.

Indeed job pages are sometimes behind a bot check. Don't try to get past it; use another route.

## 4. LinkedIn Easy Apply

1. Use the Easy Apply filter. Open the job, click Easy Apply.
2. Step through: contact info, resume (pick the mapped one), screening questions (profile facts
   only), review.
3. Untick "Follow <company>" on the review step.
4. If Next/Review/Submit is off-screen because the resume list is long, set the viewport to
   1024×900 and scroll the dialog to the bottom.
5. Submit, then confirm the "Application sent" state or the confirmation email.
6. If the pane navigates away mid-form, restart once or twice.

Jobs that say "Apply" (not Easy Apply) go to the employer's site; follow route 2.

## 5. Naukri

- **"Apply on company site"** only redirects. Naukri records nothing. Follow the link `href` to the
  company's form and try it (route 2), and search the job on Indeed (route 3).
- **Native "Apply"** often opens a recruiter chat with screening questions. Answer one question at
  a time from profile facts, press Return, and wait for the next. "Thank you for your responses"
  means it submitted.
- **Confirm** via the page text "Applied to <title>" or the history page
  (`https://www.naukri.com/myapply/historypage`). An error such as 406 or "not accepted due to
  incomplete information" means it was **not** applied.

## 6. foundit

The Apply Now form pre-fills the candidate's stored profile, which is often stale (old salary, old
employer). Correct the current salary to the profile value, leave other prefilled fields as they
are, then Confirm & Apply. If a cookie banner covers Confirm & Apply, use the covered-button
technique. Sign in with the candidate's existing Google session only if the profile explicitly
allows it for foundit.

## 7. Workable, Greenhouse, Lever, Ashby forms

These ATS forms usually need no account.

- Fill name, email, phone, location, LinkedIn, portfolio from the profile.
- **Resume check:** if a file is already attached, confirm it is the one the profile maps to this
  role. Autofill can attach an older version.
- **Resume upload:** browser panes can't always attach a local file. If the form offers "import
  from LinkedIn", "paste resume text" or a link field, use that. If a file upload is mandatory and
  can't be completed, log In progress with the link and "needs resume upload by candidate".
- **Cover letter / "why us" / opinion questions:** draft a short, specific answer from CV facts and
  put it on the question sheet for approval. Mention no salary floor or equity.
- **Salary questions:** `references/salary-rules.md`.
- **EEO / diversity questions:** choose "Prefer not to say" / "Decline to self-identify" unless the
  profile states an answer.
- Confirm the thank-you page or the "Thanks for applying" email.

## 8. Custom company forms (Zoho Recruit, Workday, others)

- Fill every field you can with profile facts, by real typing.
- Dropdowns: pick the closest true option (e.g. notice period: the shortest option that is still
  true when there is no "Immediate").
- Fields the profile can't answer (e.g. "years of agency experience" when unstated): leave the
  default if optional and flag it in Notes; if mandatory, add it to the question sheet and log In
  progress.
- Workday and similar portals need an account. If the candidate has one, leave the sign-in page open
  for them and log In progress; carry on once they are in. If a new account is needed, log Not
  applied with the link ("account required").
- A mandatory upload or CAPTCHA left at the end: stop, log In progress, and say what the candidate
  must do.

### 8a. Workday, step by step

Workday forms (`*.myworkdayjobs.com`) run over several pages, usually My Information, My Experience,
one or two question pages, disclosures and Review.

1. The candidate signs in. Choose "Apply Manually" if it is offered.
2. **My Experience:** press Add for each job, school and link first, then fill them from the CV.
   Values set by script can look filled and still fail as "required", so use real typing. Type month
   and year as digits into the date box, for example `052026`.
3. **Lists that open while you type** (field of study, skills): type, press Return, then pick the
   exact match. Close the list before pressing Save and Continue; the first click may only close it.
4. **Education level:** pick the closest true option. If a diploma isn't listed, use the highest
   listed level the candidate really holds, and keep the diploma in the Education section.
5. **Answers can reveal new questions** (for example, "not located there" adds relocation). Re-read
   the page before saving.
6. **Read the options, not just the question.** "Willing to relocate?" may really ask who pays. If the
   options go beyond the saved answer, ask.
7. **Terms and declarations** are for the candidate to approve.
8. **Review:** read the whole page against the CV and saved answers, including the address step, before
   anyone submits.

## 9. Email applications (draft only)

When a posting gives an email address (including addresses hidden by Cloudflare email
protection, readable from the `data-cfemail` attribute with `javascript_tool`):

1. Create a **draft** in the candidate's mailbox, never send unless the candidate asked for this
   run in chat.
2. Subject: "Application: <role> – <candidate name>".
3. Body: 4–6 sentences from CV facts, why this role, a link to the portfolio and showreel (as
   hyperlinks), availability (notice period). No salary floor, no equity.
4. Attach the mapped resume (from Drive or the uploaded file the profile names).
5. Log the row with Status In progress and "Email draft ready in Gmail" in Notes.

## 10. Recruiter chat-style screeners

Some boards ask questions in a chat. Answer one at a time, only from profile facts. For a
number the profile doesn't have, say you will share it in the conversation with the recruiter if
the chat allows free text; otherwise stop, add it to the question sheet and log In progress. Never invent years of experience
in a tool.

## 11. When to stop and log Not applied

Log Not applied (with the link and the exact reason) only when:

- all routes failed;
- the form needs an account the candidate doesn't have, or a payment;
- a bot check blocks the whole page, so there is no form to hand over;
- pay is below the floor, or a restriction rules the candidate out.

If one human step would finish it (upload, answer, CAPTCHA, sign-in to an existing account), it is
In progress, not Not applied. Leave the form open and hand it over.

Every Not applied row should leave the candidate able to finish in one step: link, what's missing,
and the answer you need from them.
