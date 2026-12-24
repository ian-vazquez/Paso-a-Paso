<!-- Report of the 2026-12-23 re-check. Written by /recheck. What was applied afterward is at the end. -->
# Re-check report, December 23, 2026

Ten entries checked, each by two agents who did not see each other's results. Sections 1 to 4 describe the data as it was before any change. What Ian approved and what was applied is under "Applied" at the end.

| Section | Entries |
|---|---|
| 1. Discrepancies | 9 |
| 2. Past deadline (also in section 1) | 3 |
| 3. Couldn't check | 1 |
| 4. No changes found | 0 |

How to read this:

- "Null" also covers empty lists and empty text. "Same" means the agent's value matches the entry.
- Each quote was looked for again on the live page. All were found. Regions' site blocked repeat visits for a while with a bot check, but it loaded again later and its quotes were found there too. Text inside images (USHLI's sponsor logo) can't be matched by a script.
- "Ian decides" means the pages don't settle it. Where I lean one way, I say so.
- All ten entries have `translation_reviewed: true`. Any approved change to English text means changing Spanish you approved, so that needs your OK too.

## 1. Discrepancies

### burger-king-scholars-2027

Pages: [scholarship page](https://scholarshipamerica.org/scholarship/burgerking/) (P1), [high school list](https://scholarshipamerica.org/students/scholarships-for-high-school-students/) (P2)

| Field | Current | Agent A | Agent B | Quote | Page | Suggested fix |
|---|---|---|---|---|---|---|
| cycle_status | open | closed; reopening not found | closed_reopens | "Applications Currently Closed" / "(Opening October 2027)" | P1 / P2 | `closed_reopens`. Agent A didn't open P2 |
| opens_month | null | 10 | 10 | "the application period is from October 15, 2026, through December 15, 2026." | P1 | `10` |
| renewable | null | false | false | "Awards are not renewable and cannot be deferred; however, past recipients may reapply" | P1 | `false` |
| application_language | en | both (also French) | both (also French) | "complete the application in English, Spanish or French." | P1 | `both` |
| grade_levels | hs_senior | hs_senior, college | hs_senior, college | "Be a past recipient of the Burger King Scholarship who is a current college undergraduate" | P1 | Ian decides. College is for past winners only, so I lean toward leaving it |
| degree_types | null | not named | all three, from school types | "accredited two- or four-year college, university or vocational-technical school" | P1 | Ian decides (question 5) |
| amount_max | 60000 | 60000 | 60000, with a caveat | "General Track – Awards of $1,000 or $5,000" / "Up to 3 James W. McLamore WHOPPER® scholarships of $60,000" | P1 | Keep. Add to notes: the $60,000 awards need U.S. or Canadian citizenship and a 3.5 GPA |
| apply_url | burgerking.scholarsapply.org | not linked now | not linked now | No such link on the page while closed | P1 | Ian decides. I lean toward `null` until it reopens |
| requirements.other | transcript, Form 1040 | also full-time enrollment | also full-time enrollment | "Plan to enroll full-time, without interruption, for the entire 2027-28 academic year" | P1 | Add full-time enrollment |
| summary | "living in the US" | also Puerto Rico, Guam, Canada | same as A | "Be living in the United States, Puerto Rico, Guam or Canada" | P1 | Optional wording fix |
| notes | "11:59 PM CT" | not on the page | only in the page's data record | "December 15, 2026 11:59 PM" | [data record](https://scholarshipamerica.org/wp-json/wp/v2/scholarship/36815) | Drop the time; the deadline has passed |

### regions-riding-forward-q4-2026

Pages: [contest page](https://www.regions.com/about-regions/inclusion-belonging-impact/supporting-communities/essay-contest-scholarship) (P1), [2026 rules PDF](https://www.regions.com/-/media/pdfs/about-regions/Official-Rules-2026-Regions-Riding-Forward-Scholarship-Contest.PDF) (P2)

Both agents confirmed the December 31, 2026 deadline.

| Field | Current | Agent A | Agent B | Quote | Page | Suggested fix |
|---|---|---|---|---|---|---|
| residency | national | 15 states, no exact match | same as A | "The “Eligible States” are defined as the following states: Alabama, Arkansas, […] Tennessee and Texas." | P1 | Ian decides. No allowed value fits. I lean toward keeping it, since the summary says "eligible state" |
| opens_month | null | 10 (this quarter) | 10, or 1 for the year | "the Q-4 Contest begins on 10/01/26 and ends on 12/31/26" | P1 | `10`, since this entry is the Q-4 contest |
| apply_url | null | aim.applyists.net/RidingForward | same as A | "Complete an online Quarterly Contest application" | P1 | Add it (question 6) |
| grade_levels | null | college; high school allowed, grade not named | college, hs_senior | "Have at least one (1) year (or at least 18 semester hours) remaining before your undergraduate college graduation." / "If you are not yet in college, begin your freshman year of college no later than the start of the 2027 – 2028 college academic school year." | P1 | Add `college`. Ian decides on `hs_senior` (question 4) |
| categories | merit | closest fit | not stated | "each judge will award up to a total of 100 points" | P2 | Ian decides. I lean toward keeping it |
| sponsor | Regions | Regions Bank | Regions Bank | "Regions Bank, 1900 Fifth Ave. N., Birmingham, AL 35203." | P1 | `Regions Bank` |
| requirements.other | empty | essay or video; no AI; parent signature if a minor | same as A | "Written Essays must be 500 words or less." / "Video Essays must be no more than 3 minutes in length" | P1 | Add: a written essay (500 words or less) or a video (3 minutes or less); under 18 needs a parent or guardian's signature |

### taco-bell-live-mas-2027

Pages: [main](https://tacobellfoundation.org/live-mas-scholarship/) (P1), [FAQ](https://tacobellfoundation.org/live-mas-scholarship/eligibilityfaq/) (P2), [new applicant terms](https://tacobellfoundation.org/wp-content/uploads/2027_Live_Mas_Scholarship_New_Applicant_TC.pdf) (P3)

Both agents confirmed the January 5, 2027 deadline, 5 PM Pacific.

| Field | Current | Agent A | Agent B | Quote | Page | Suggested fix |
|---|---|---|---|---|---|---|
| requirements.other, summary: résumé | "No […] résumé needed" | no support | not mentioned | The word is on none of the pages. The list is "GPA, test scores, transcripts or recommendation letters are not required to apply." | P2 | Remove "résumé". Say no GPA, test scores, transcripts or recommendation letters |
| requirements.other, summary: video | two-minute video | 30 seconds to 2 minutes | same as A | "Video (30 seconds–2 minutes), or Essay (250–500 words)." | P2 | "a video of 30 seconds to 2 minutes" |
| requirements.recs_needed | null | 0 | 0 | "transcripts or recommendation letters are not required to apply." | P2 | `0` |
| requirements.fafsa_required | null | false | false | "No. You do not need to upload FAFSA or tax documents with your application." | P2 | `false` |
| requirements.essay_required | null | null | false (essay or video) | "Submit one (1) original response in ONE of the following formats" | P2 | Ian decides. I lean toward `null`, since the text explains the choice |
| categories | merit | partly; need is a factor | merit not stated; need is a factor | "For 2027, financial need is considered as one factor for new applicants." / "may include individuals who do not demonstrate financial need." | P2 / P3 | Ian decides whether to add `need_based` (question 2) |
| opens_month | null | 10 | 10 | "Application window: October 13, 2026 – January 5, 2027 at 5 PM PST" | P2 | `10` |
| grade_levels | null | college; high school allowed, grade not named | same as A | "currently enrolled in an accredited post-high school/post-secondary program" / "What happens if I win and I’m still in high school?" | P2 | Add `college`. Ian decides on `hs_senior` (question 4) |
| apply_url | null | apply.mykaleidoscope.com/program/livemas2027 | same as A | "APPLY NOW" button | P1 | Add it (question 6) |
| notes | no time, no minors rule | 5 PM PST; minors need permission | same as A | "APPLICATION DEADLINE: JANUARY 5, 2027 at 5 PM PST" / "must obtain and submit written permission from his/her/their parent/legal guardian" | P1 / P3 | Add both |

### amazon-future-engineer-2027

Page: [scholarships page](https://www.amazonfutureengineer.com/scholarships)

Both agents confirmed the January 5, 2027 deadline.

| Field | Current | Agent A | Agent B | Quote | Suggested fix |
|---|---|---|---|---|---|
| amount_min | 10000 | null | null | "if you have a funding gap of $8,000 annually, the Amazon Future Engineer scholarship will pay out $8,000 each year" | `null` |
| amount_display, summary | "$10,000 per year" | "up to" $10,000 | same as A | "Amazon will award up to $10,000 each year of your 4-year degree program (up to $40,000 total)." | "Up to $10,000 per year, up to $40,000 total" |
| opens_month | null | 11 | 11 | "Application Opens" / "November 3, 2026" | `11` |
| requirements.citizenship_required | null | null | true, with a caveat | "Must be authorized to work in the U.S. Example: Employment Authorization Document holder, Permanent Resident, or U.S. Citizen." | Keep `null`. It is a work rule, and requirements.other already says so |
| requirements.recs_needed | null | null (number not stated) | null | "Teacher Recommendation Deadline" / "January 8, 2027" | Keep `null`. Add the teacher recommendation date to notes |
| requirements.other | CS or engineering course | also robotics; transcript, Form 1040, proof of course; finalist assessment | same as A | "where computer science, engineering, or robotics is the subject." / "You will need your high school transcripts, your parents'/guardians most recent 1040 tax forms, and proof" | Add robotics, the documents and the finalist assessment |
| apply_url | null | scholarshipamerica.org/scholarship/amazonfutureengineer/ | same as A | "Apply Now" button | Add it (question 6) |
| application_language | en | not stated | not stated | No quote | Question 7 |

### apia-scholars-general-2027

Pages: [scholarships](https://apiascholars.org/scholarships/) (P1), [FAQ](https://apiascholars.org/scholarships/application-support/faq/) (P2), [guide](https://apiascholars.org/scholarships/application-support/application-guide-tips/) (P3)

Both agents confirmed the January 15, 2027 deadline, 11:59 PM Eastern.

| Field | Current | Agent A | Agent B | Quote | Page | Suggested fix |
|---|---|---|---|---|---|---|
| name | APIA Scholars General Scholarship | APIA Scholarship | APIA Scholarship | "The 2027-2028 APIA Scholarship Application is open from November 15, 2026 until January 15, 2027." | P1 | `APIA Scholarship` |
| requirements.essay_required | null | true | true | "Prompt for the required essay:" | P3 | `true` |
| requirements.recs_needed | null | 0 | 0 | "does not require any supporting documents such as recommendation letters." | P3 | `0` |
| requirements.citizenship_required | null | true | true | "Be a citizen, national, or legal permanent resident of the United States, the Republic of the Marshall Islands, Federated States of Micronesia, or the Republic of Palau" | P1 | `true` (question 3). The card would say "U.S. citizenship or residency required" |
| grade_levels | null | hs_senior, college | hs_senior, college | "You will be considered as a graduating high school student for our purposes." / "Our scholarships are open to applicants who will be an undergraduate student in the 2027-2028 academic year." | P2 | `hs_senior`, `college` |
| opens_month | null | 11 | 11 | "November 15, 2026 at 12am ET" | P1 | `11` |
| categories: first_gen | included | a focus, not a requirement | same as A | "APIA Scholars has a focus on supporting students who live at or below the poverty line and are in the first generation of their family to attend college." | P1 | Keep. The page states the focus |
| summary | "must be enrolling" | enrolling or already enrolled | same as A | "Be enrolling/enrolled as an undergraduate degree student" | P1 | Add "or already enrolled" |
| apply_url | null | apiascholars.scholarshipapps.org | same as A | "Click Here to Apply" | P1 | Add it (question 6) |
| application_language | en | not stated | not stated | No quote | – | Question 7 |

### hagan-scholarship-2027

Pages: [application](https://haganscholarships.org/application/) (P1), [timeline](https://haganscholarships.org/timeline/) (P2), [Particulars PDF](https://haganscholarships.org/wp-content/uploads/2026/11/Scholarship_Particulars_su3.pdf) (P3), [Q&A](https://haganscholarships.org/q-a/) (P4), [brochure PDF](https://haganscholarships.org/wp-content/uploads/2026/10/11-12-26-HSF-FALL-U.S.-BROCHURE-su3-1.pdf) (P5), [tips PDF](https://haganscholarships.org/wp-content/uploads/2026/10/HSF-U.S.-Application-Tips-10-2-26-su3-.pdf) (P6), [description](https://haganscholarships.org/description/) (P7), [colleges](https://haganscholarships.org/universities/) (P8)

| Field | Current | Agent A | Agent B | Quote | Page | Suggested fix |
|---|---|---|---|---|---|---|
| deadline | 2026-12-01 | 2027-03-15 | 2027-03-15 | "Application Submittal Deadline March 15, 2027." | P2 | `2027-03-15` |
| cycle_status | open | upcoming | upcoming | "Application available January 15, 2027." | P2 | `upcoming` |
| opens_month | null | 1 | 1 | same quote | P2 | `1` |
| sponsor | Hagan Scholarships | Hagan Scholarship Foundation | same as A | "Hagan Scholarship Foundation" | P1 | `Hagan Scholarship Foundation` |
| amount_max, amount_display | null | 60000 | 60000 | "Up to $60,000 over 8 consecutive semesters." / "up to $7,500 each semester" | P4 / P7 | `60000`; "Up to $7,500 per semester, up to $60,000 total" |
| renewable | null | true | true | "The scholarship is renewable for up to seven additional consecutive semesters" | P5 | `true` |
| requirements.citizenship_required | null | false | false | "All students who meet the eligibility criteria can apply regardless of citizenship." | P1 | `false` |
| requirements.fafsa_required | null | true for finalists | true for citizen finalists | "U.S. Citizens selected as Finalists must provide the first two pages of their FAFSA Summary." / "All finalists and recipients must provide the first two pages of their FAFSA Summary" | P1 / P3 | Ian decides. The pages conflict. I lean toward `null`, with the text explaining it |
| requirements.essay_required | null | true, indirect | true, indirect | "The Personal Essay and Four-Year Plan are important documents." | P6 | Ian decides. No page says "required" |
| requirements.other | letter; finalists' FAFSA | also transcript; non-citizen finalists show a passport or green card | same as A | "Must provide a current copy of the applicant’s High School Transcript." / "Copy of Foreign Passport or Green Card." | P1 | Add both. Say the FAFSA step is for U.S. citizen finalists |
| eligible_institutions | null (means any) | only the sponsor's 1,317 schools | same as A | "Hagan Scholars can attend 1,317 colleges and universities." / "The University of Texas at El Paso" | P4 / P8 | Ian decides. Too many to list. I lean toward saying in the summary that it's a set list that includes UTEP |
| degree_types | null | bachelor, indirect | bachelor, indirect | "Each is a four-year or higher institution" | P8 | Question 5 |
| summary | no homeschool rule | home-schooled and online students excluded | same as A | "Home-schooled students and students attending online high schools are not eligible." | P3 | Add it |
| summary: 240 hours | "You must work 240 hours" | only for the fall payment | same as A | "Must work 240 hours from January 1, 2027 until September 1, 2027 to be eligible for a fall semester disbursement." | P1 | Say it is needed for the fall payment |
| notes | grants only | one application only; less covered for some non-citizens | one application only | "Applicants can apply one time only." / "Room and board, transportation and personal expenses, Essential Funds, and Study Abroad Awards are available only to U.S. students." | P1 / P3 | Add both. P3 counts green card holders as "U.S. students" |
| application_language | en | not stated | not stated | No quote | – | Question 7 |

### equitable-excellence-2027

Pages: [current page](https://equitable.com/foundation/equitable-excellence-scholarship) (P1), [old copy, the entry's source_url](https://www1.equitable.com/foundation/equitable-excellence-scholarship) (P2), [foundation page](https://equitable.com/foundation) (P3)

| Field | Current | Agent A | Agent B | Quote | Page | Suggested fix |
|---|---|---|---|---|---|---|
| source_url | the www1 address | out of date; use P1 | same as A | "The 2025 application cycle is now closed." | P2 | `https://equitable.com/foundation/equitable-excellence-scholarship` |
| categories | merit | need_based; merit not stated | same as A | "Applicants must show financial need." | P1 | Add `need_based`. Ian decides whether `merit` stays (question 2) |
| requirements.other | empty | must show financial need | same as A | same quote | P1 | Add it here and in the summary |
| cycle_status | open | deadline passed; reopening not stated | unknown | "now open and will be active through Tuesday, December 22nd, 2026." | P1 | `unknown`. No page says it reopens |
| amount_max, amount_display | 5000, "$5,000" | 5000 a year, $20,000 total | 20000 total | "a $5,000 renewable scholarship for up to four years of their undergraduate study, for a total of $20,000 in financial support." | P1 | Ian decides on `20000`. I lean toward yes, to match how Amazon is recorded. Display: "$5,000 per year, up to $20,000 total" |
| amount_display | "up to 100 awards" | 100 | 100 | "100 high school seniors receive renewable $5,000 awards" | P3 | "100 awards" |
| summary: renewal | up to 3 years or a bachelor's | not on these pages | not on these pages | "for up to four years of their undergraduate study" | P1 | "for up to four years in total" |
| summary: enrollment | plan to enroll | full-time, accredited | same as A | "plans to enroll full-time in an accredited two- or four-year college or university" | P1 | Add "full-time" and "accredited" |
| summary: private, homeschool | not eligible | says only "public" | same as A | "Be a current public high school senior" | P1 | Remove that sentence. "Public school" already covers it |
| notes: employees | cannot apply | not on these pages | not found | No quote | – | Ian decides. It may come from the Scholarship America page, which the rules kept both agents off |
| apply_url | null | scholarshipamerica.org/scholarship/equitableexcellence/ | same as A | "To learn more and apply for the Equitable Excellence Scholarship®, visit" | P1 | Add it (question 6) |
| application_language | en | not stated | not stated | No quote | – | Question 7 |

### dr-juan-andrade-jr-2027

Page: [scholarship page](https://www.ushli.org/dr-juan-andrade-jr-scholarship-for-young-hispanic-leaders/)

Both agents confirmed the December 30, 2026 deadline, 11:00 PM Central.

| Field | Current | Agent A | Agent B | Quote | Suggested fix |
|---|---|---|---|---|---|
| notes | empty | letters due the same day, requested only after applying | same as A | "Once your application is submitted, an email will be sent to your references" / "All letters of recommendation are due December 30, 2026." | Add this and the 11:00 PM CT time. **Urgent** |
| requirements.citizenship_required | null | false | false | "Non-U.S. Citizens are eligible to apply" | `false` |
| renewable | null | false | false | "one-time, non-renewable scholarship of $1,000." | `false` |
| grade_levels | null | hs_senior, college | hs_senior, college | "This includes high school seniors, college freshmen, sophomores, and juniors up to age 25." | `hs_senior`, `college` |
| summary: age | not mentioned | up to 25 | up to 25 | same quote | Add "up to age 25" |
| summary: year | "fall 27, spring 28" | wording has changed | same as A | "for the Fall 27- Spring 28 academic year." | "the 2027–28 academic year" |
| categories | need_based | need_based | need_based, merit (softer) | "Letters should focus on the applicant’s leadership abilities and past academic performance" | Keep. The page doesn't call it merit |
| degree_types | null | not named | associate, bachelor, by inference | "an accredited four-year or two-year institution" | Question 5 |
| residency | national | no quote; inferred | national | "in an accredited four-year or two-year institution in the U.S. or U.S. territories" | Keep. No home limit is stated |
| apply_url | null | form.jotform.com/262604893623159 | same as A | "Apply now" button | Add it (question 6) |
| application_language | en | not stated | not stated | No quote | Question 7 |

### army-rotc-scholarship-2027

Pages: [scholarships](https://www.goarmy.com/careers-and-jobs/find-your-path/army-officers/rotc/scholarships) (P1), [ROTC](https://www.goarmy.com/careers-and-jobs/find-your-path/army-officers/rotc) (P2), [find schools](https://www.goarmy.com/careers-and-jobs/find-your-path/army-officers/rotc/find-schools) (P3)

| Field | Current | Agent A | Agent B | Quote | Page | Suggested fix |
|---|---|---|---|---|---|---|
| deadline | 2027-01-18 | 2027-01-18 (next round) | 2027-03-08 (last round) | "Round 02 Due January 18, 2027" / "Round 03 Due March 8, 2027" | P1 | Ian decides. I lean toward keeping January 18 and changing it after that round. Either way, notes need both |
| notes | next round only | also Round 3 and a March 4 start-by date | same as A | "Applications must be started no later than March 4, 2027 to be eligible for review" | P1 | Add both dates |
| opens_month | null | 6 | 6 | "ROTC scholarship applications open on June 14, 2026." | P1 | `6` |
| grade_levels | null | hs_senior, college | hs_senior, college | "for the High School Class of 2027" / "You’re eligible if you are a high school student enrolling in college, enrolled in college, or an active-duty enlisted Soldier." | P1 | `hs_senior`, `college` |
| amount_display | Tuition covered 100% | tuition and fees or room and board, plus stipends | same as A | "covering either tuition and fees or room and board" / "an extra $420 each month throughout the school year for expenses like housing, along with $1,200 each year to spend on books." | P1 | "Full tuition and fees, or room and board, plus $420 a month during the school year and $1,200 a year for books". P2 says "up to the full cost of tuition" |
| summary: age | 17 and under 31 | in the year of commissioning | same as A | "Be at least 17 and under 31 in year of commissioning" | P1 | Add "in the year you become an officer" |
| summary: diploma | diploma | or equivalent | same as A | "Have a high school diploma or equivalent" | P1 | Add "or equivalent" |
| summary: commission, body standard, GPA scope | not mentioned | stated | stated | "Agree to accept a commission and serve in the Army" / "Meet the physical waist-to-height ratio (WHtR) standards" / "at least 2.50 if you’re in high school while applying" | P1 | Add briefly |
| source_url | goarmy.com | redirects to www | same as A | – | P1 | Optional: use the www address |
| residency | national | no direct quote | national | "ROTC programs are offered at a wide variety of universities and colleges across the nation." | P3 | Keep. No home limit is stated |
| apply_url | null | army-aie.experience.crmforce.mil/applyscholarship/notice-and-consent | same as A | "create an account and log in (Opens in new window) to the Scholarship Application" | P1 | Add it (question 6) |
| application_language | en | not stated | not stated | No quote | – | Question 7 |

## 2. Past deadline

| Entry | Deadline | Next cycle on an official page? | Quote | Link |
|---|---|---|---|---|
| hagan-scholarship-2027 | 2026-12-01 | **Yes, with dates.** Opens January 15, 2027; due March 15, 2027 | "Application available January 15, 2027." / "Application Submittal Deadline March 15, 2027." | [timeline](https://haganscholarships.org/timeline/) |
| burger-king-scholars-2027 | 2026-12-15 | **Yes, month only.** October 2027 | "(Opening October 2027)" | [high school list](https://scholarshipamerica.org/students/scholarships-for-high-school-students/) |
| equitable-excellence-2027 | 2026-12-22 | **Not stated.** The page still says it is open | "now open and will be active through Tuesday, December 22nd, 2026." | [current page](https://equitable.com/foundation/equitable-excellence-scholarship) |

The site already hides `open` entries whose deadline has passed, so none of these shows as open to students today.

## 3. Couldn't check

| Entry | Page | How it failed |
|---|---|---|
| jfk-profile-in-courage-essay-2027 | https://www.jfklibrary.org/essaycontest | HTTP 403 for both agents and for a later retry: a Cloudflare bot check ("Just a moment..."). Nobody tried to get around it |

Nothing in this entry is confirmed or contradicted, including its January 11, 2027 deadline. The agents' work gives no basis for a new `last_verified` date. Ian needs to open the page in a browser.

**Ian's own reading, December 23, 2026.** Ian opened the page and reports: the contest is open to U.S. high school students in grades 9 to 12, and citizenship is mentioned only for students at schools overseas. Claude and the agents have not seen this page, so there is no copied quote here.

**Ian's own check, December 23, 2026.** Ian also confirmed on the contest's official pages the January 11, 2027 deadline, the prizes and the topic (an act of political courage in 1917 or later). On that basis Ian set this entry's `last_verified` to 2026-12-23. This is Ian's check, not the agents'.

## 4. No changes found

None.

## Questions for Ian

1. **Spanish.** May I update the Spanish on entries you already approved wherever the English changes?
2. **Categories.** Add `need_based` to Taco Bell, where need is one factor? Keep `merit` on Equitable, Regions and Taco Bell, though no page uses the word?
3. **APIA citizenship.** Set `citizenship_required` to `true`? The card would then say "U.S. citizenship or residency required." That fits permanent residents, but not the Marshall Islands, Micronesia and Palau, which requirements.other already covers. I lean toward yes.
4. **High school students.** Regions and Taco Bell accept them without naming a grade. Add `hs_senior`?
5. **Degree types.** When a page says only "two-year or four-year", do we record `associate` and `bachelor`? This affects Burger King, Hagan and USHLI. Taco Bell's entry already does.
6. **Application links.** Add the ones the sponsors link to? They are on other domains, so the agents didn't open them. A script loaded three by accident while checking quotes (Burger King, Regions, Taco Bell): all answered, and nothing from them was used as evidence. The site doesn't show `apply_url` yet.
7. **Application language.** Six entries say `en` with no quote, and the schema has no "unknown." Keep `en`? I lean toward yes.
8. **Row by row.** The other "Ian decides" rows: Burger King (grade levels, apply link), Regions (residency), Taco Bell (essay), Hagan (FAFSA, essay, colleges), Equitable (amount, employee rule), Army ROTC (deadline).

## Applied

Ian answered on December 23, 2026.

**Applied to `data/scholarships.json`:**

- Every row with a specific suggested fix, except application links and APIA's `citizenship_required`. Optional rows were left out.
- My stated lean on the "Ian decides" rows. That includes `apply_url` set to `null` on Burger King, and Hagan's summary naming a set college list that includes UTEP.
- `need_based` added to Equitable. `hs_senior` and `college` added to Regions and Taco Bell.
- Equitable: `amount_max` 20000, employee note left in. Hagan: `essay_required` left `null`.
- Regions: `essay_required` set to `null`, and the summary says "essay or video."
- Hagan: the summary says students can apply regardless of citizenship and that fall applicants can't apply again. It shows under "Opening soon" for January 2027.
- Dr. Juan Andrade Jr.: a note tells students to apply early and why.
- JFK, from Ian's reading: `citizenship_required` set to `null`, and "U.S. citizens" removed from both summaries.
- `translation_reviewed` set to `false` on all ten entries.
- `last_verified` set to 2026-12-23 on the nine entries the agents could read.

**JFK's `last_verified`:** first left at 2026-11-17, because the re-check rules don't allow a date on a "Couldn't check" entry. Ian then checked the official pages personally and told Claude to set 2026-12-23.

**For the tags task:** the open questions are now 1 to 8 in section 10 of `docs/overview.md`. **For the cards feature:** the application links are in the tables above.

### Spanish check

Two fresh agents checked the 25 changed texts, then two more checked the 17 that were reworded. Both back-translations matched the English on eligibility, citizenship, amounts, deadlines and requirements. The first Spanish-only reader found unclear wording, and most of it was fixed.

Ian then approved fixing the gaps that were left, wording only:

1. Hagan: the summary names the class of 2027 and the 2025 income year, in both languages. The page says "For students in the 2027 high school graduating class." and "Parents’ Adjusted Gross Household Income reported for 2025 Federal Income Tax Purposes must not have exceeded $125,000."
2. Hagan: "Essential Funds" is explained in both languages. The Particulars PDF says "receive $1,000 to buy essential items for college".
3. APIA: the Spanish now makes clear that citizen, national and permanent resident apply to all four places, as the scholarships page says. The FAQ still words this more narrowly.
4. Burger King: an explanation of "community applications" was added, then removed at Ian's request, because the page doesn't define the term. The notes say only "community applications" in both languages.

Two more fresh agents checked these five texts. The back-translation matched. The reader found one unclear sentence, in Hagan's Spanish notes: it now says plainly that students must request the grants if they qualify for the grants. That rewrite is the reader's own and was not checked again. The reader also suggested dropping "todos" from APIA's Spanish summary. It stays, because the English and the sponsor's page both say "all undergraduate students."

Left as it is, by Ian's choice: "residentes legales" on Regions and Taco Bell.

## Supporting quotes

The tables in section 1 have the quotes and links for most changed values. This table adds the ones they left out, so this report stands on its own. Each quote was found on the page it links to on December 23, 2026.

| Entry | What it supports | Quote | Link |
|---|---|---|---|
| burger-king-scholars-2027 | notes: $60,000 awards, citizenship | "Citizens of the United States or Canada" | [page](https://scholarshipamerica.org/scholarship/burgerking/) |
| burger-king-scholars-2027 | notes: $60,000 awards, GPA | "at least 3.5 or higher on a 4.0 scale" | [page](https://scholarshipamerica.org/scholarship/burgerking/) |
| burger-king-scholars-2027 | notes: first 30,000 | "Scholarship America will only review the first 30,000 community applications received" | [page](https://scholarshipamerica.org/scholarship/burgerking/) |
| burger-king-scholars-2027 | notes: who runs it | "The program is administered by Scholarship America" | [page](https://scholarshipamerica.org/scholarship/burgerking/) |
| burger-king-scholars-2027 | requirements.other: transcript | "A current, complete high school or college transcript of grades must be uploaded with your application." | [page](https://scholarshipamerica.org/scholarship/burgerking/) |
| burger-king-scholars-2027 | requirements.other: Form 1040 | "a copy of the first two pages of the most recently filed IRS Form 1040" | [page](https://scholarshipamerica.org/scholarship/burgerking/) |
| regions-riding-forward-q4-2026 | essay_required, summary: essay or video | "you must submit one (1) essay (an “Essay”), which may be either in written form (a “Written Essay”) or on video (a “Video Essay”)" | [page](https://www.regions.com/-/media/pdfs/about-regions/Official-Rules-2026-Regions-Riding-Forward-Scholarship-Contest.PDF) |
| regions-riding-forward-q4-2026 | requirements.other: minors | "If you are a Minor, you must also have your parent or legal guardian agree to the Terms and Conditions and the Official Rules by electronically signing the Quarterly Application." | [page](https://www.regions.com/-/media/pdfs/about-regions/Official-Rules-2026-Regions-Riding-Forward-Scholarship-Contest.PDF) |
| regions-riding-forward-q4-2026 | summary: eligible states, in full | "The “Eligible States” are defined as the following states: Alabama, Arkansas, Florida, Georgia, Iowa, Illinois, Indiana, Kentucky, Louisiana, Mississippi, Missouri, North Carolina, South Carolina, Tennessee and Texas." | [page](https://www.regions.com/about-regions/inclusion-belonging-impact/supporting-communities/essay-contest-scholarship) |
| regions-riding-forward-q4-2026 | summary: residency | "Be a legal U.S. resident of one of the Eligible States." | [page](https://www.regions.com/about-regions/inclusion-belonging-impact/supporting-communities/essay-contest-scholarship) |
| regions-riding-forward-q4-2026 | summary: age | "Be age 16 or older." | [page](https://www.regions.com/about-regions/inclusion-belonging-impact/supporting-communities/essay-contest-scholarship) |
| regions-riding-forward-q4-2026 | summary: GPA | "have a cumulative grade point average of at least 2.0 in school" | [page](https://www.regions.com/about-regions/inclusion-belonging-impact/supporting-communities/essay-contest-scholarship) |
| taco-bell-live-mas-2027 | summary: ages | "Between 16 and 26 years of age" | [page](https://tacobellfoundation.org/live-mas-scholarship/eligibilityfaq/) |
| taco-bell-live-mas-2027 | summary, grade_levels: on track or enrolled | "On track to apply for (pending receipt of a high school diploma or G.E.D. equivalent) or currently enrolled in an accredited post-high school/post-secondary program" | [page](https://tacobellfoundation.org/live-mas-scholarship/eligibilityfaq/) |
| taco-bell-live-mas-2027 | summary: amounts | "award scholarships ranging from $5,000, $10,000, and $25,000" | [page](https://tacobellfoundation.org/wp-content/uploads/2027_Live_Mas_Scholarship_New_Applicant_TC.pdf) |
| taco-bell-live-mas-2027 | summary: renewal | "Scholarships may be renewed up to three (3) times following the initial award" | [page](https://tacobellfoundation.org/live-mas-scholarship/eligibilityfaq/) |
| taco-bell-live-mas-2027 | notes: residency | "Legal resident of the 50 United States and the District of Columbia" | [page](https://tacobellfoundation.org/live-mas-scholarship/eligibilityfaq/) |
| taco-bell-live-mas-2027 | notes: military families | "the dependent child of an active-duty member of the U.S. military" | [page](https://tacobellfoundation.org/live-mas-scholarship/eligibilityfaq/) |
| amazon-future-engineer-2027 | requirements.other: assessment instead of course | "Students who have not taken this course can opt-in to take an assessment offered by Amazon." | [page](https://www.amazonfutureengineer.com/scholarships) |
| amazon-future-engineer-2027 | requirements.other: finalists | "If you are selected as a finalist, you will be asked to take an assessment specific to your selected track" | [page](https://www.amazonfutureengineer.com/scholarships) |
| amazon-future-engineer-2027 | summary: seniors | "Be a high school senior in the U.S." | [page](https://www.amazonfutureengineer.com/scholarships) |
| amazon-future-engineer-2027 | summary: need | "Must demonstrate financial need." | [page](https://www.amazonfutureengineer.com/scholarships) |
| amazon-future-engineer-2027 | summary: GPA | "Have a minimum cumulative grade point average of 2.3 on a 4.0 scale (or its equivalent)." | [page](https://www.amazonfutureengineer.com/scholarships) |
| amazon-future-engineer-2027 | summary: degree | "Plan to attain a bachelor’s degree" | [page](https://www.amazonfutureengineer.com/scholarships) |
| amazon-future-engineer-2027 | summary: fields, first track | "Computer Science, Computer Engineering, Data Science, Information Systems or Related field" | [page](https://www.amazonfutureengineer.com/scholarships) |
| amazon-future-engineer-2027 | summary: fields, second track | "Electrical Engineering, Automation Engineering, Mechanical Engineering, Industrial Engineering or Related Field" | [page](https://www.amazonfutureengineer.com/scholarships) |
| apia-scholars-general-2027 | summary: who it is open to | "Scholarships at APIA Scholars are open to applications from all undergraduate students attending U.S. accredited colleges or universities." | [page](https://apiascholars.org/scholarships/) |
| apia-scholars-general-2027 | summary, requirements.other: need | "Be able to demonstrate and communicate high financial need for education" | [page](https://apiascholars.org/scholarships/) |
| apia-scholars-general-2027 | summary: degrees | "students pursuing an associate or bachelor’s degree are eligible to apply" | [page](https://apiascholars.org/scholarships/) |
| hagan-scholarship-2027 | summary: class of 2027 | "For students in the 2027 high school graduating class." | [page](https://haganscholarships.org/application/) |
| hagan-scholarship-2027 | summary: U.S. high schools | "Must attend a high school located in one of the fifty states or the District of Columbia." | [page](https://haganscholarships.org/wp-content/uploads/2026/11/Scholarship_Particulars_su3.pdf) |
| hagan-scholarship-2027 | summary: 2025 income | "Parents’ Adjusted Gross Household Income reported for 2025 Federal Income Tax Purposes must not have exceeded $125,000." | [page](https://haganscholarships.org/application/) |
| hagan-scholarship-2027 | summary: colleges not allowed | "The scholarship cannot be used to attend a community college, junior college, or online institution." | [page](https://haganscholarships.org/application/) |
| hagan-scholarship-2027 | summary: paid work | "Work must be regularly scheduled non-family employment performed under supervision for compensation." | [page](https://haganscholarships.org/application/) |
| hagan-scholarship-2027 | summary: 4-year schedule | "Must maintain a four-year graduation schedule" | [page](https://haganscholarships.org/application/) |
| hagan-scholarship-2027 | requirements.other: letter | "Must provide an “unsealed” Letter of Recommendation." | [page](https://haganscholarships.org/application/) |
| hagan-scholarship-2027 | requirements.other: SAI | "The FAFSA Summary must show the SAI." | [page](https://haganscholarships.org/application/) |
| hagan-scholarship-2027 | requirements.other: non-citizen finalists | "Non-U.S. Citizens selected as Finalists must provide Proof of non-U.S. Citizenship." | [page](https://haganscholarships.org/application/) |
| hagan-scholarship-2027 | requirements.other: where pages differ | "Those who are not U.S. citizens and cannot file a FAFSA must instead provide a copy of their foreign passport photo page or Permanent Resident Card (green card)." | [page](https://haganscholarships.org/wp-content/uploads/2026/11/Scholarship_Particulars_su3.pdf) |
| hagan-scholarship-2027 | notes: grants | "Must apply for Federal and State grants if eligible." | [page](https://haganscholarships.org/application/) |
| hagan-scholarship-2027 | notes: who counts as a U.S. student | "a recipient who is a U.S. citizen or a resident alien for federal tax purposes, including a lawful permanent resident (green card holder)" | [page](https://haganscholarships.org/wp-content/uploads/2026/11/Scholarship_Particulars_su3.pdf) |
| hagan-scholarship-2027 | notes: Essential Funds | "receive $1,000 to buy essential items for college" | [page](https://haganscholarships.org/wp-content/uploads/2026/11/Scholarship_Particulars_su3.pdf) |
| hagan-scholarship-2027 | notes: Essential Funds, first year | "First-year undergraduate recipients who are U.S. citizens or resident aliens" | [page](https://haganscholarships.org/wp-content/uploads/2026/11/Scholarship_Particulars_su3.pdf) |
| equitable-excellence-2027 | amount_display: teacher gift | "we ask each recipient to identify a teacher who made a significant difference in his or her academic journey." | [page](https://equitable.com/foundation/equitable-excellence-scholarship) |
| equitable-excellence-2027 | amount_display: gift card | "Equitable will provide a $500 gift card to each educator" | [page](https://equitable.com/foundation/equitable-excellence-scholarship) |
| equitable-excellence-2027 | summary: where students live | "resides in one of the 50 U.S. states, District of Columbia or Puerto Rico" | [page](https://equitable.com/foundation/equitable-excellence-scholarship) |
| dr-juan-andrade-jr-2027 | notes: deadline time | "Application Deadline: December 30, 2026 at 11:00 PM CT" | [page](https://www.ushli.org/dr-juan-andrade-jr-scholarship-for-young-hispanic-leaders/) |
| dr-juan-andrade-jr-2027 | summary: enrolled or accepted | "Applicants must be enrolled or accepted for enrollment as full-time undergraduate students" | [page](https://www.ushli.org/dr-juan-andrade-jr-scholarship-for-young-hispanic-leaders/) |
| dr-juan-andrade-jr-2027 | summary: need | "Applicants must demonstrate a verifiable need for financial support" | [page](https://www.ushli.org/dr-juan-andrade-jr-scholarship-for-young-hispanic-leaders/) |
| army-rotc-scholarship-2027 | summary: fitness tests | "Pass the Army Physical Fitness Assessment (PFA), then the Army Fitness Test (AFT) upon contract completion" | [page](https://www.goarmy.com/careers-and-jobs/find-your-path/army-officers/rotc/scholarships) |
| army-rotc-scholarship-2027 | summary: service | "a future service obligation of eight years in the Army" | [page](https://www.goarmy.com/careers-and-jobs/find-your-path/army-officers/rotc/scholarships) |
| army-rotc-scholarship-2027 | summary: citizenship | "Be a U.S. citizen" | [page](https://www.goarmy.com/careers-and-jobs/find-your-path/army-officers/rotc/scholarships) |
| army-rotc-scholarship-2027 | summary: tests | "Have taken the SAT or ACT" | [page](https://www.goarmy.com/careers-and-jobs/find-your-path/army-officers/rotc/scholarships) |
| army-rotc-scholarship-2027 | summary: GPA | "Have an unweighted high school GPA of at least 2.50 if you’re in high school while applying" | [page](https://www.goarmy.com/careers-and-jobs/find-your-path/army-officers/rotc/scholarships) |
| army-rotc-scholarship-2027 | summary: specific schools | "can be applied to any of the 1,000+ participating schools" | [page](https://www.goarmy.com/careers-and-jobs/find-your-path/army-officers/rotc/scholarships) |
| army-rotc-scholarship-2027 | notes: first round | "Round 01 Due October 12, 2026" | [page](https://www.goarmy.com/careers-and-jobs/find-your-path/army-officers/rotc/scholarships) |

Three changes have no quote, because there is nothing to quote:

- **Burger King, `apply_url` emptied:** the [page](https://scholarshipamerica.org/scholarship/burgerking/) has no application link while closed.
- **Equitable, `cycle_status` set to `unknown`:** the [page](https://equitable.com/foundation/equitable-excellence-scholarship) doesn't say whether it reopens.
- **JFK, summary and `citizenship_required`:** these rest on Ian's own reading of the [contest page](https://www.jfklibrary.org/essaycontest). See section 3.
