<!-- Evidence for Part 2 of the tags and data fields feature. It backs every value changed in data/scholarships.json. Nothing to run. -->
# Tags batch, December 26-27, 2026: evidence

Status: **approved by Ian on December 27, 2026** and applied to `data/scholarships.json` the same day.

- `last_verified` is 2026-12-27 on UTEP, El Paso Community Foundation, FirstLight and Hispanic Scholarship Consortium, by Ian's decision. The other ten keep their dates.
- `translation_reviewed` is `false` on UTEP, El Paso Community Foundation and FirstLight because their text changed.

- Covers the twelve fields in Part 2, plus every field that changes on the entries that got a full re-check.
- "No change" means the value on the site today now has its quote.
- `null` means the page doesn't say. `[]` means the page says there is no restriction. "Any accredited U.S. college" counts as no restriction.
- Every quote with a link was matched word for word against the page's text on December 27, 2026, except Regions, which was matched against the December 23 files. A slash separates two quotes.

## burger-king-scholars-2027

December 23 quotes, found again on December 27, 2026.

| Field | Value | Quote | Page |
|---|---|---|---|
| categories | `merit`, `need_based` (no change) | "consideration will be given to each applicant’s academic record (33%), participation in school/community activities and work experience (34%) and financial need (33%)" | [page](https://scholarshipamerica.org/scholarship/burgerking/) |
| grade_levels | `hs_senior` (no change) | "Be first-time applicants who are graduating 2027 high school seniors" | [page](https://scholarshipamerica.org/scholarship/burgerking/) |
| residency | `national` (no change) | "Be living in the United States, Puerto Rico, Guam or Canada" | [page](https://scholarshipamerica.org/scholarship/burgerking/) |
| degree_types | `associate`, `bachelor`, `trade_technical` (was `null`) | "at an accredited two- or four-year college, university or vocational-technical school" | [page](https://scholarshipamerica.org/scholarship/burgerking/) |
| eligible_institutions | `[]` (was `null`) | "The scholarships can be applied towards any education-related expenses at accredited, two- or four-year colleges/universities, and vocational-technical schools in the United States, Puerto Rico, Guam or Canada" | [page](https://scholarshipamerica.org/scholarship/burgerking/) |
| gpa_min | 2.0 (no change) | "Have a cumulative high school grade point average of 2.0 or higher on a 4.0 scale, or the equivalent" | [page](https://scholarshipamerica.org/scholarship/burgerking/) |
| application_language | `both` (no change) | "complete the application in English, Spanish or French" | [page](https://scholarshipamerica.org/scholarship/burgerking/) |

- Left null (no quote found): fields_of_study, demographics, institutions_list_url, sat_min, requirements.citizenship. The $60,000 awards need U.S. or Canadian citizenship, which is a rule for some awards only and is already in the notes.
- Couldn't fetch: none.

## regions-riding-forward-q4-2026

**Page blocked on December 27, 2026** (bot check, two tries). By Ian's decision, these quotes are the ones printed in the [December 23 report](../recheck-2026-12-23/report.md).

| Field | Value | Quote | Page |
|---|---|---|---|
| notes: closing time | December 31, 2026 at 10:59 PM El Paso time (sponsor: 11:59:59 PM Central) | "The entry deadline for each Quarterly Contest is 11:59:59 PM Central Time on the applicable Quarterly Contest period end date" | [page](https://www.regions.com/about-regions/inclusion-belonging-impact/supporting-communities/essay-contest-scholarship) |
| categories | `merit` (no change) | "each judge will award up to a total of 100 points" | [page](https://www.regions.com/-/media/pdfs/about-regions/Official-Rules-2026-Regions-Riding-Forward-Scholarship-Contest.PDF) |
| grade_levels | `hs_senior`, `college` (no change) | "Have at least one (1) year (or at least 18 semester hours) remaining before your undergraduate college graduation." / "If you are not yet in college, begin your freshman year of college no later than the start of the 2027 – 2028 college academic school year." | [page](https://www.regions.com/about-regions/inclusion-belonging-impact/supporting-communities/essay-contest-scholarship) |
| residency | `texas` (was `national`) | "The “Eligible States” are defined as the following states: Alabama, Arkansas, Florida, Georgia, Iowa, Illinois, Indiana, Kentucky, Louisiana, Mississippi, Missouri, North Carolina, South Carolina, Tennessee and Texas." / "Be a legal U.S. resident of one of the Eligible States." | [page](https://www.regions.com/about-regions/inclusion-belonging-impact/supporting-communities/essay-contest-scholarship) |
| gpa_min | 2.0 (no change) | "have a cumulative grade point average of at least 2.0 in school" | [page](https://www.regions.com/about-regions/inclusion-belonging-impact/supporting-communities/essay-contest-scholarship) |
| application_language | `en` (no change) | Rests on Ian's statement of December 25, 2026 that every form so far has been in English. No agent saw this form | – |

- **Closing time:** the December 23 report doesn't print this quote. Both December 23 agents copied it into their own notes, which aren't committed. The page was blocked on December 27.
- **Hand check:** Ian confirmed on December 27, 2026 that Texas is on the list of eligible states.
- Left null (no quote in the report): degree_types, eligible_institutions, institutions_list_url, fields_of_study, demographics, sat_min, requirements.citizenship. "Legal U.S. resident" alone isn't a citizenship rule.
- Couldn't fetch: both Regions pages, so nobody could look again for "no restriction" wording.

## taco-bell-live-mas-2027

December 23 quotes, found again on December 27, 2026.

| Field | Value | Quote | Page |
|---|---|---|---|
| categories | `merit`, `need_based` (`need_based` is new) | "New Applicants are evaluated holistically based on (1) their passion and how they’ve pursued it, (2) a meaningful community experience and how it has shaped them, (3) the impact they’ve made or hope to make, and (4) financial need." / "financial need is one factor that will be considered, but scholarship recipients may include individuals who do not demonstrate financial need." | [page](https://tacobellfoundation.org/live-mas-scholarship/eligibilityfaq/) / [page](https://tacobellfoundation.org/wp-content/uploads/2027_Live_Mas_Scholarship_New_Applicant_TC.pdf) |
| notes: closing time | January 5, 2027 at 6 PM El Paso time (sponsor: 5 PM Pacific) | "Application window: October 13, 2026 – January 5, 2027 at 5 PM PST" | [page](https://tacobellfoundation.org/live-mas-scholarship/eligibilityfaq/) |
| summary: need is one factor | new sentence | "Yes. For 2027, financial need is considered as one factor for new applicants." | [page](https://tacobellfoundation.org/live-mas-scholarship/eligibilityfaq/) |
| grade_levels | `hs_senior`, `college` (no change) | "On track to apply for (pending receipt of a high school diploma or G.E.D. equivalent) or currently enrolled in an accredited post-high school/post-secondary program" / "What happens if I win and I’m still in high school?" | [page](https://tacobellfoundation.org/live-mas-scholarship/eligibilityfaq/) / [page](https://tacobellfoundation.org/live-mas-scholarship/eligibilityfaq/) |
| degree_types | `associate`, `bachelor`, `trade_technical` (no change) | "accredited two-year and four-year colleges, universities, vocational-technical, and trade schools" | [page](https://tacobellfoundation.org/wp-content/uploads/2027_Live_Mas_Scholarship_New_Applicant_TC.pdf) |
| residency | `national` (no change) | "A legal resident of the 50 United States and the District of Columbia" | [page](https://tacobellfoundation.org/wp-content/uploads/2027_Live_Mas_Scholarship_New_Applicant_TC.pdf) |
| eligible_institutions | `[]` (was `null`) | "Scholarships must be utilized at an accredited post-high school/postsecondary educational program (including accredited two- and four-year colleges, universities, vocational-technical, and trade schools in the 50 United States or D.C.)" | [page](https://tacobellfoundation.org/wp-content/uploads/2027_Live_Mas_Scholarship_New_Applicant_TC.pdf) |
| application_language | `en` (no change) | Rests on Ian's statement of December 25, 2026 that every form so far has been in English. No agent saw this form | – |

- Left null (no quote found): fields_of_study, demographics, institutions_list_url, gpa_min, sat_min, requirements.citizenship. The page says GPA and test scores are not required, so there is no minimum to record.
- Couldn't fetch: none.

## amazon-future-engineer-2027

December 23 quotes, found again on December 27, 2026.

| Field | Value | Quote | Page |
|---|---|---|---|
| categories | `need_based`, `field_specific` (no change) | "Must demonstrate financial need." | [page](https://www.amazonfutureengineer.com/scholarships) |
| categories: `merit` | added, by Ian's decision: a scored test helps choose the winners | "Your scores will be considered alongside the rest of your application." / "After all finalist assessments are evaluated, we will select and notify the winners." | [page](https://www.amazonfutureengineer.com/scholarships) |
| requirements.citizenship | `other_rule` (was `null`) | "Must be authorized to work in the U.S. Example: Employment Authorization Document holder, Permanent Resident, or U.S. Citizen." | [page](https://www.amazonfutureengineer.com/scholarships) |
| grade_levels, residency | `hs_senior`, `national` (no change) | "Be a high school senior in the U.S." | [page](https://www.amazonfutureengineer.com/scholarships) |
| degree_types | `bachelor` (no change) | "Plan to attain a bachelor’s degree" | [page](https://www.amazonfutureengineer.com/scholarships) |
| fields_of_study | `cs`, `stem` (no change) | "Computer Science, Computer Engineering, Data Science, Information Systems or Related field" / "Electrical Engineering, Automation Engineering, Mechanical Engineering, Industrial Engineering or Related Field" | [page](https://www.amazonfutureengineer.com/scholarships) |
| gpa_min | 2.3 (no change) | "Have a minimum cumulative grade point average of 2.3 on a 4.0 scale (or its equivalent)." | [page](https://www.amazonfutureengineer.com/scholarships) |
| application_language | `en` (no change) | Rests on Ian's statement of December 25, 2026 that every form so far has been in English. No agent saw this form | – |

- The work rule is already written in `requirements.other`, which `other_rule` needs.
- Left null (no quote found): eligible_institutions, institutions_list_url, demographics, sat_min.
- Couldn't fetch: none.

## apia-scholars-general-2027

December 23 quotes, found again on December 27, 2026, plus one blind agent.

| Field | Value | Quote | Page |
|---|---|---|---|
| categories | `need_based`, `first_gen`, `demographic` (`demographic` is new) | "please note that the selection process prioritizes those who demonstrate significant financial need." | [page](https://apiascholars.org/scholarships/) |
| demographics | `first_gen`, `aapi` (`aapi` is new) | "APIA Scholars has a focus on supporting students who live at or below the poverty line and are in the first generation of their family to attend college." / "with a special focus for students who:" / "Represent the diversity, geographically and ethnically, of the APIA community, especially those who have historically and currently been underrepresented on college campuses" | [page](https://apiascholars.org/scholarships/) / [page](https://apiascholars.org/wp-content/uploads/2026/11/2026-APIA-Scholarship-and-Grants-Brochure.pdf) |
| notes: closing time | January 15, 2027 at 9:59 PM El Paso time (sponsor: 11:59 PM Eastern) | "January 15, 2027 at 11:59pm ET" / "January 15, 2027 at 11:59pm Eastern Time" | [page](https://apiascholars.org/scholarships/) / [page](https://apiascholars.org/scholarships/application-support/faq/) |
| summary: open to all | stays | "Scholarships at APIA Scholars are open to applications from all undergraduate students attending U.S. accredited colleges or universities." / "We welcome students from all backgrounds to apply" / "The APIA Scholarship is open to all students enrolling, or are currently enrolled, in a U.S. accredited college or university as a degree-seeking undergraduate student" | [page](https://apiascholars.org/scholarships/) / [page](https://apiascholars.org/wp-content/uploads/2026/11/2026-APIA-Scholarship-and-Grants-Brochure.pdf) |
| requirements.citizenship | `other_rule` (was `null`) | "Be a citizen, national, or legal permanent resident of the United States, the Republic of the Marshall Islands, Federated States of Micronesia, or the Republic of Palau" | [page](https://apiascholars.org/scholarships/) |
| residency | `null` (was `national`) | "If you meet all eligibility criteria, including plans to attend a U.S. accredited university or college in fall 2027, then you do not need to be living in the U.S. to apply." | [page](https://apiascholars.org/scholarships/application-support/faq/) |
| grade_levels | `hs_senior`, `college` (no change) | "You will be considered as a graduating high school student for our purposes." / "Our scholarships are open to applicants who will be an undergraduate student in the 2027-2028 academic year." | [page](https://apiascholars.org/scholarships/application-support/faq/) |
| degree_types | `associate`, `bachelor` (no change) | "students pursuing an associate or bachelor’s degree are eligible to apply" | [page](https://apiascholars.org/scholarships/) |
| eligible_institutions | `[]` (was `null`) | "all undergraduate students attending U.S. accredited colleges or universities" | [page](https://apiascholars.org/scholarships/) |
| application_language | `en` (no change) | Claude and the blind agent opened the public start page on December 27, 2026 and saw it in English: https://apiascholars.scholarshipapps.org/. Nobody signed in | – |

- The brochure is on the sponsor's own site. It prints no year; its web address is dated November 2026.
- Left null (no quote found): fields_of_study, institutions_list_url, gpa_min, sat_min.
- Couldn't fetch: none.

## utep-future-miner-2027

Two agents, one blind, on December 27, 2026. Ian approved the pages, including the Loya page. The application portal wasn't opened by agents. Ian checked it on December 27, 2026: the deadline is January 31, and it shows no eligibility rules.

| Field | Value | Quote | Page |
|---|---|---|---|
| requirements.citizenship | `not_required` (was `null`) | "Open to US and international students in their high school senior year." / "Undergraduate, graduate, US and international students are all encouraged to apply." | [page](https://www.utep.edu/financial-aid/types-of-aid/scholarships.html) |
| residency | `national` (no change) | "Open to US and international students in their high school senior year." | [page](https://www.utep.edu/financial-aid/types-of-aid/scholarships.html) |
| summary, requirements.other: Terry and Loya exception | new | "Open to US citizens and permanent residents who are also Texas residents and in their high school senior year." / "Open to engineering majors in their high school senior year who are US citizens/permanent residents and who are also Texas residents" | [page](https://www.utep.edu/financial-aid/types-of-aid/scholarships.html) / [page](https://www.utep.edu/paying-for-college/) |
| summary: some scholarships have their own rules | new, wording approved by Ian | "over six hundred different donor-funded scholarships with different eligibility criteria, like college, field of study, GPA, etc." | [page](https://www.utep.edu/financial-aid/types-of-aid/scholarships.html) |
| requirements.other: Loya deadline | January 31, 2027 (was January 11) | "Deadline to apply: January 31, 2027." / Also Ian's own reading of the application form, December 27, 2026: January 31 | [page](https://www.utep.edu/lp/loyascholars/) / – |
| requirements.other: Terry deadline | January 11, 2027 (no change) | "January 11th, 2027 at 11:59 pm MST" | [page](https://www.utep.edu/student-affairs/terryscholars/become-a-scholar/) |
| requirements.other: one optional extra section | no change | Ian's own reading of the application, November 9, 2026 | – |
| requirements.other: Loya majors | new | "Loya Scholars may pursue any undergraduate degree within the Miguel A. Loya College of Engineering, which includes 11 engineering programs and a computer science program." | [page](https://www.utep.edu/lp/loyascholars/) |
| summary: class rank | "top 25% of their high school class" (was "junior class") | "Students in the top 25% of their high school class may apply for the UTEP Excellence, UTEP Presidential, Terry and Loya Scholarships" | [page](https://www.utep.edu/engineering/mining-engineering/scholarships/) |
| summary: Presidential | "up to 10 students" removed | No official page read says it | – |
| summary: Excellence amount | $8,000 to $32,000 over four years (was "$2,000–$8,000 per year, renewable up to 4 years") | "$8,000 – $32,000 divided over four years." | [page](https://www.utep.edu/financial-aid/types-of-aid/scholarships.html) |
| summary: Presidential amount | adds "after other grants and scholarships". The Spanish makes clear that housing is covered | "Covers the student's full cost of attendance after other grants and scholarships." / "Includes living on campus at no cost." | [page](https://www.utep.edu/financial-aid/types-of-aid/scholarships.html) |
| summary: matching, admission | English: no change. Spanish: reworded, by Ian's decision, so "matching" doesn't sound like guaranteed money | "ScholarMine is UTEP’s scholarship portal that matches you to hundreds of funding opportunities" / "While your scholarship application is reviewed, complete your admission application" | [page](https://www.utep.edu/lp/loyascholars/) |
| amount_min, amount_display | 1000; "From $1,000 to full cost of attendance" (was `null`; "Varies by scholarship") | "Scholarship amounts range from $1,000 to full-ride scholarships that cover your entire cost of attendance, including living on campus at no cost." | [page](https://www.utep.edu/financial-aid/scholarmine/) |
| grade_levels | `hs_senior` (was `null`) | "For High School Seniors" / "Start a new scholarship application or access a saved one to be considered for the UTEP Excellence and Presidential Scholarships" | [page](https://www.utep.edu/financial-aid/scholarmine/) |
| opens_month | 10 (was `null`) | "ScholarMine opens every year on October 1" | [page](https://www.utep.edu/paying-for-college/) |
| requirements.essay_required | `null` (no change), by Ian's rule | "The application asks you to list your past experiences and answer essay questions" / It doesn't say every applicant must write one | [page](https://www.utep.edu/financial-aid/types-of-aid/scholarships.html) / – |
| categories | `merit` (no change) | "Scholarships are awards based on merit, awarded to students who demonstrate academic excellence, athletic or artistic talent, leadership, volunteering, or other traits." | [page](https://www.utep.edu/financial-aid/types-of-aid/scholarships.html) |
| deadline | 2027-01-31 (no change) | "Apply by January 31, 2027 to be considered for most scholarships." | [page](https://www.utep.edu/financial-aid/scholarmine/) |
| eligible_institutions | `UTEP` (no change) | "ScholarMine is UTEP's scholarship application portal" | [page](https://www.utep.edu/financial-aid/types-of-aid/scholarships.html) |
| application_language | `en` (no change) | Rests on Ian's statement of December 25, 2026 that every form so far has been in English. No agent saw this form | – |
| notes, and the two essays' topics | removed: notes are empty in both languages | Ian's decision, December 27, 2026, so students don't think those are all they need. Notes can't be `null` under the schema | – |
| requirements.other: "Check the application for everything you need to submit" | new | Ian's wording, December 27, 2026 | – |

- **Loya deadline conflict.** The Loya page and the scholarships page say January 31. The Paying for College page says January 11: "Apply by January 11" ([page](https://www.utep.edu/paying-for-college/)). Ian's November reading of the application gave January 11 for both. Ian read the application form again on December 27, 2026 and it says January 31, so that date is used and the card has no January 11 warning for Loya.
- **Loya and Texas.** The Loya page's own list says "U.S. citizen or U.S. permanent resident" and doesn't mention Texas. The two other UTEP pages do, quoted above.
- Need isn't a rule for the whole application: "sometimes – but not always – require students to have financial need".
- Left null (no quote for the whole application): degree_types, fields_of_study, demographics, institutions_list_url, gpa_min, sat_min, renewable, essay_required, recs_needed, fafsa_required, accepts_tasfa, interview.
- Couldn't fetch: an older UTEP freshman scholarship page (404).

## el-paso-community-foundation

**Ian's own reading of the logged-in portal, December 27, 2026.** Agents can't sign in. The public page was read only to check one line in the notes.

| Field | Value | Quote | Page |
|---|---|---|---|
| summary | new text | Ian's reading: 49 listings are open, many for students at one high school. El Paso Electric is no longer listed. The six funds the card names are all still listed: Makios Technology Fund, El Paso Military Officers Association memorial, El Paso in Austin, Catherine L. McPike, Joe and Halina Kallaby/SEAot Leadership Award and Fabens High School | – |
| notes: closing time | February 15, 2027 at 10:59 PM El Paso time (sponsor: 11:59 PM Central) | Ian's reading of the portal, November 9, 2026: 11:59 PM CST. No copied quote | – |
| notes: deadlines | new text | Ian's reading: 47 listings close February 15, 2027. El Paso Youth Victims Fund closes April 15, 2027. Robert J. McLellan closes December 31, 2026 | – |
| notes: public page | no change | "Applications open January 1 and are due May 1." | [page](https://epcf.org/grants-and-scholarships/apply-for-a-scholarship) |
| residency | `null` (was `el_paso_county`) | Ian's reading: the list shows no general rule on where students live | – |
| deadline | 2027-02-15 (no change) | Ian's reading, December 27, 2026 | – |
| categories | `regional` (no change) | Ian's reading: these are local scholarships | – |
| application_language | `en` (no change) | Rests on Ian's statement of December 25, 2026 that every form so far has been in English. No agent saw this form | – |

- Left null, by Ian's reading of the list (no general rule): grade_levels, gpa_min, sat_min, degree_types, fields_of_study, requirements.citizenship. Also null: demographics, eligible_institutions, institutions_list_url.

## firstlight-graduating-seniors-2027

Two agents, one blind, on December 27, 2026. **Not open yet.**

| Field | Value | Quote | Page |
|---|---|---|---|
| cycle_status, opens_month | `upcoming`, 1 (no change) | "Stay Tuned For Our 2027 Scholarship Opportunity Coming January 2027!" | [page](https://firstlightcommunityfoundation.org/scholarships/) |
| residency | `el_paso_county` (was `national`), by Ian's decision | "designed to support graduating high school seniors in El Paso and Doña Ana County as they begin their journey into higher education or trade school." | [page](https://firstlightcommunityfoundation.org/scholarships/) |
| summary: area | new | Same quote. "The Las Cruces area" is Ian's wording, to help students recognize Doña Ana County | – |
| grade_levels | `hs_senior` (no change) | "graduating high school seniors in El Paso and Doña Ana County" | [page](https://firstlightcommunityfoundation.org/scholarships/) |
| categories | `regional` (no change) | "graduating high school seniors in El Paso and Doña Ana County" | [page](https://firstlightcommunityfoundation.org/scholarships/) |
| application_language | `en` (no change) | Rests on Ian's statement of December 25, 2026. The 2027 form isn't up. Both agents saw the 2026 form's public page in English | – |

- The quote behind residency and grade has no year. It describes the whole program.
- **2026 rules, not used:** "Class of 2026 graduate from El Paso, Fort Bliss, or Doña Ana" / "Enrolling in a 2- or 4-year college or trade school" / "Minimum 2.5 GPA".
- Left null (no 2027 quote): amounts, renewable, deadline, degree_types (Ian: wait for the 2027 rules), eligible_institutions, institutions_list_url, gpa_min, sat_min, fields_of_study, demographics, and all requirements.
- Couldn't fetch: none.

## hagan-scholarship-2027

December 23 quotes, found again on December 27, 2026, plus one blind agent.

| Field | Value | Quote | Page |
|---|---|---|---|
| degree_types | `bachelor` (was `null`) | "Each is a four-year or higher institution" / "The scholarship cannot be used to attend a community college, junior college, or online institution." | [page](https://haganscholarships.org/universities/) / [page](https://haganscholarships.org/application/) |
| eligible_institutions | `UTEP`, `New Mexico State University` (was `null`) | "The University of Texas at El Paso" / "New Mexico State University-Main Campus" | [page](https://haganscholarships.org/universities/) |
| institutions_list_url | https://haganscholarships.org/universities/ (was `null`) | "Hagan Scholars can attend the following colleges and universities." | [page](https://haganscholarships.org/universities/) |
| categories | `merit`, `need_based` (no change) | "Recipients are selected based on academic ability, achievement in and out of school, personal goals, and financial need." / "BOTH. Applicants must authenticate genuine financial need in order to attend college." | [page](https://haganscholarships.org/wp-content/uploads/2026/11/Scholarship_Particulars_su3.pdf) / [page](https://haganscholarships.org/q-a/) |
| residency | `national` (no change) | "The Hagan Scholarship is a nationwide need-based merit scholarship." / "Must attend a high school located in the United States." | [page](https://haganscholarships.org/wp-content/uploads/2026/11/Scholarship_Particulars_su3.pdf) / [page](https://haganscholarships.org/application/) |
| grade_levels | `hs_senior` (no change) | "For students in the 2027 high school graduating class." | [page](https://haganscholarships.org/application/) |
| gpa_min | 3.5 (no change) | "Must have achieved a 3.50 CGPA" | [page](https://haganscholarships.org/application/) |
| requirements.citizenship | `not_required` (no change) | "All students who meet the eligibility criteria can apply regardless of citizenship." | [page](https://haganscholarships.org/application/) |
| demographics | `null` (no change), by Ian's decision: this is about fair selection, not who the scholarship is for | "regardless of applicant’s race, creed, color, sexual orientation, religion, disability, or sex." | [page](https://haganscholarships.org/description/) |
| application_language | `en` (no change) | Rests on Ian's statement of December 25, 2026 that every form so far has been in English. No agent saw this form | – |

- The college list was read to the end: 1,317 rows. Texas Tech's Health Sciences Center is listed for Lubbock only, so the El Paso one isn't included.
- Left null (no quote found): fields_of_study, sat_min.
- Couldn't fetch: none. The form opens after January 15, 2027.

## equitable-excellence-2027

December 23 quotes, found again on December 27, 2026.

| Field | Value | Quote | Page |
|---|---|---|---|
| categories | `need_based` (`merit` removed, by Ian's decision) | "Applicants must show financial need." | [page](https://equitable.com/foundation/equitable-excellence-scholarship) |
| degree_types | `associate`, `bachelor` (was `null`) | "plans to enroll full-time in an accredited two- or four-year college or university in the United States" | [page](https://equitable.com/foundation/equitable-excellence-scholarship) |
| eligible_institutions | `[]` (was `null`) | "an accredited two- or four-year college or university in the United States" | [page](https://equitable.com/foundation/equitable-excellence-scholarship) |
| residency | `national` (no change) | "resides in one of the 50 U.S. states, District of Columbia or Puerto Rico" | [page](https://equitable.com/foundation/equitable-excellence-scholarship) |
| grade_levels | `hs_senior` (no change) | "Be a current public high school senior" | [page](https://equitable.com/foundation/equitable-excellence-scholarship) |
| gpa_min | 2.5 (no change) | "Have a minimum grade point average of 2.5 on a 4.0 scale" | [page](https://equitable.com/foundation/equitable-excellence-scholarship) |
| application_language | `en` (no change) | Rests on Ian's statement of December 25, 2026 that every form so far has been in English. No agent saw this form | – |

- No words on Equitable's site say winners are chosen on grades, achievements or judged work.
- Left null (no quote found): fields_of_study, demographics, institutions_list_url, sat_min, requirements.citizenship.
- Couldn't fetch: none.

## dr-juan-andrade-jr-2027

December 23 quotes, found again on December 27, 2026.

| Field | Value | Quote | Page |
|---|---|---|---|
| demographics, categories | `hispanic`, and `demographic` added (was `null`; `need_based` only) | **Ian's decision.** The support is the page's address, ".../dr-juan-andrade-jr-scholarship-for-young-hispanic-leaders/". The page's text states no heritage rule: https://www.ushli.org/dr-juan-andrade-jr-scholarship-for-young-hispanic-leaders/ | – |
| notes: closing time | December 30, 2026 at 10:00 PM El Paso time (sponsor: 11:00 PM Central) | "Application Deadline: December 30, 2026 at 11:00 PM CT" | [page](https://www.ushli.org/dr-juan-andrade-jr-scholarship-for-young-hispanic-leaders/) |
| categories: `need_based` | no change | "Applicants must demonstrate a verifiable need for financial support" | [page](https://www.ushli.org/dr-juan-andrade-jr-scholarship-for-young-hispanic-leaders/) |
| degree_types | `associate`, `bachelor` (was `null`) | "in an accredited four-year or two-year institution in the U.S. or U.S. territories" | [page](https://www.ushli.org/dr-juan-andrade-jr-scholarship-for-young-hispanic-leaders/) |
| eligible_institutions | `[]` (was `null`) | "in an accredited four-year or two-year institution in the U.S. or U.S. territories" | [page](https://www.ushli.org/dr-juan-andrade-jr-scholarship-for-young-hispanic-leaders/) |
| residency | `null` (was `national`) | The page sets no rule on where a student lives, only where the college is | – |
| grade_levels | `hs_senior`, `college` (no change) | "This includes high school seniors, college freshmen, sophomores, and juniors up to age 25." | [page](https://www.ushli.org/dr-juan-andrade-jr-scholarship-for-young-hispanic-leaders/) |
| requirements.citizenship | `not_required` (no change) | "Non-U.S. Citizens are eligible to apply" | [page](https://www.ushli.org/dr-juan-andrade-jr-scholarship-for-young-hispanic-leaders/) |
| application_language | `en` (no change) | Rests on Ian's statement of December 25, 2026 that every form so far has been in English. No agent saw this form | – |

- Left null (no quote found): fields_of_study, institutions_list_url, gpa_min, sat_min.
- Couldn't fetch: none.

## jfk-profile-in-courage-essay-2027

**Ian's own reading.** The site blocks agents, and nobody tried to get around it.

| Field | Value | Quote | Page |
|---|---|---|---|
| grade_levels | `hs_freshman`, `hs_sophomore`, `hs_junior`, `hs_senior` (was `null`) | Ian's reading, December 23, 2026: open to U.S. high school students in grades 9 to 12 | – |
| residency | `national` (no change) | Same reading: U.S. high school students | – |
| categories | `merit` (no change) | Ian's reading, November 17, 2026: only the essay is judged | – |
| application_language | `en` (no change) | Rests on Ian's statement of December 25, 2026 that every form so far has been in English. No agent saw this form | – |

- **Hand check:** Ian confirmed grades 9 to 12 on December 27, 2026.
- Left null: degree_types, eligible_institutions, institutions_list_url, fields_of_study, demographics, gpa_min, sat_min, requirements.citizenship.
- Couldn't fetch: https://www.jfklibrary.org/essaycontest, not tried again.

## army-rotc-scholarship-2027

December 23 quotes, found again on December 27, 2026, plus one blind agent.

| Field | Value | Quote | Page |
|---|---|---|---|
| eligible_institutions | `UTEP`, `New Mexico State University` (was `null`) | "University of Texas at El Paso" / "New Mexico State University" | [page](https://www.goarmy.com/content/dam/goarmy/static/data/schools.json) |
| institutions_list_url | https://www.goarmy.com/careers-and-jobs/find-your-path/army-officers/rotc/find-schools (was `null`) | "can be applied to any of the 1,000+ participating schools" / "Search the location, university, or college you’re interested in for more information." | [page](https://www.goarmy.com/careers-and-jobs/find-your-path/army-officers/rotc/scholarships) / [page](https://www.goarmy.com/careers-and-jobs/find-your-path/army-officers/rotc/find-schools) |
| residency | `null` (was `national`) | No page read sets a rule on where a student lives | – |
| categories | `merit` (no change) | "ROTC scholarships are awarded based on academic achievements" | [page](https://www.goarmy.com/careers-and-jobs/find-your-path/army-officers/rotc/scholarships) |
| grade_levels | `hs_senior`, `college` (no change) | "upon completion of your junior year of high school or as a college student." | [page](https://www.goarmy.com/careers-and-jobs/find-your-path/army-officers/rotc/scholarships) |
| requirements.citizenship | `citizens_only` (no change) | "Be a U.S. citizen" | [page](https://www.goarmy.com/careers-and-jobs/find-your-path/army-officers/rotc/scholarships) |
| gpa_min | 2.5 (no change) | "Have an unweighted high school GPA of at least 2.50 if you’re in high school while applying" | [page](https://www.goarmy.com/careers-and-jobs/find-your-path/army-officers/rotc/scholarships) |
| fields_of_study | `[]` (was `null`), by Ian's decision. The quote is from the general ROTC page | "Yes, you can choose any college major you wish and still commission as an Officer through ROTC when you graduate." | [page](https://www.goarmy.com/careers-and-jobs/find-your-path/army-officers/rotc) |
| degree_types | `null` (no change), by Ian's decision: no degree is named | "two-year scholarships are more common for those who attend certain participating two-year community colleges before transferring to a four-year university." | [page](https://www.goarmy.com/careers-and-jobs/find-your-path/army-officers/rotc/scholarships) |
| application_language | `en` (no change) | Rests on Ian's statement of December 25, 2026. The public link was opened on December 27, 2026, but only an empty page loaded | – |

- The school list was read to the end: 1,076 schools. EPCC, Doña Ana Community College and Texas Tech Health Sciences Center El Paso aren't on it.
- **Hand check:** Ian did not check this entry by hand. It was in the random sample.
- Left null (no quote found): demographics, sat_min. The SAT or ACT is required, with no minimum score.
- Couldn't fetch: the application form.

## hispanic-scholarship-consortium-2027

Two agents, one blind, on December 27, 2026. **Not open yet.** Only `last_verified` changes.

| Field | Value | Quote | Page |
|---|---|---|---|
| cycle_status, opens_month | `upcoming`, 1 (no change) | "Applications for the 2027-28 Academic Year will open January 2027." | [page](https://www.hispanicscholar.org/apply) |
| grade_levels | `hs_senior`, `college` (no change) | "is open to graduating high school seniors and current certificate, associate, and bachelor degree students" | [page](https://www.hispanicscholar.org/apply) |
| degree_types | `associate`, `bachelor` (no change) | "Plan to enroll on a full-time or part-time basis in a certificate or associate, bachelor degree program" | [page](https://www.hispanicscholar.org/apply) |
| categories, demographics | `demographic`, `hispanic` (no change) | "Be of Hispanic/Latino heritage" | [page](https://www.hispanicscholar.org/apply) |
| residency | `texas` (no change) | "Reside in Texas" | [page](https://www.hispanicscholar.org/apply) |
| gpa_min | 2.5 (no change) | "Hold a cumulative GPA of 2.5 or higher on a 4.0 scale" | [page](https://www.hispanicscholar.org/apply) |
| application_language | `en` (no change) | Rests on Ian's statement of December 25, 2026 that every form so far has been in English. No agent saw this form | – |

- Left null: everything else. The only words for those fields are in the FAQ below.
- Couldn't fetch: none. No application form is linked yet.

**Saved for when the 2027 application opens. Not used, by Ian's decision, because the [FAQ](https://www.hispanicscholar.org/faqs) shows no year.** Read December 27, 2026.

| Would support | Quote |
|---|---|
| Amounts, $1,000 to $5,000 a year | "Scholarships range from $1,000 – $5,000 per academic year. Average scholarships are $2,000." |
| `merit` and `need_based` | "Successful candidates are selected on the basis of academic achievement, financial need, community service, personal strengths, and leadership." |
| Citizenship `not_required` | "No, HSC accepts applications from all Texas residents regardless of US citizenship." |
| Accepts TASFA | "If you qualify for financial aid under SB 1528/HB 1403, then you must submit a copy of the FAFSA or TASFA based on your institution. Applications without a copy of their SAR or TASFA will not be reviewed." |
| Renewable, for most | "The majority of our scholarships are renewable to eligible candidates up to four or five years depending on area of study." |
| Colleges, no restriction | "are planning on or are currently attending an accredited two or four-year college or university of higher learning" |
| Recommendation form | "An instructor, coach, advisor, mentor and/or employer must complete this form. A relative may not complete it." |
| First-gen encouraged | "First-generation college students and students from low-income households are strongly encouraged to apply." |
| Conflict to settle: certificates | "strictly for degree programs". The apply page accepts certificate programs |


# Applied to data/scholarships.json, December 27, 2026

The proof for each line is in that entry's section above. "Text" means new wording, in the data file.

| Entry | Field | Before | After |
|---|---|---|---|
| burger-king-scholars-2027 | eligible_institutions | null | `[]` |
| burger-king-scholars-2027 | degree_types | null | `["associate", "bachelor", "trade_technical"]` |
| regions-riding-forward-q4-2026 | residency | `national` | `texas` |
| regions-riding-forward-q4-2026 | notes.en | text | text |
| regions-riding-forward-q4-2026 | notes.es | text | text |
| taco-bell-live-mas-2027 | categories | `["merit"]` | `["merit", "need_based"]` |
| taco-bell-live-mas-2027 | eligible_institutions | null | `[]` |
| taco-bell-live-mas-2027 | summary.en | text | text |
| taco-bell-live-mas-2027 | summary.es | text | text |
| taco-bell-live-mas-2027 | notes.en | text | text |
| taco-bell-live-mas-2027 | notes.es | text | text |
| amazon-future-engineer-2027 | categories | `["need_based", "field_specific"]` | `["merit", "need_based", "field_specific"]` |
| amazon-future-engineer-2027 | requirements.citizenship | null | `other_rule` |
| apia-scholars-general-2027 | categories | `["need_based", "first_gen"]` | `["need_based", "first_gen", "demographic"]` |
| apia-scholars-general-2027 | residency | `national` | null |
| apia-scholars-general-2027 | eligible_institutions | null | `[]` |
| apia-scholars-general-2027 | demographics | `["first_gen"]` | `["first_gen", "aapi"]` |
| apia-scholars-general-2027 | requirements.citizenship | null | `other_rule` |
| apia-scholars-general-2027 | notes.en | empty | text |
| apia-scholars-general-2027 | notes.es | empty | text |
| utep-future-miner-2027 | amount_min | null | `1000` |
| utep-future-miner-2027 | amount_display.en | text | text |
| utep-future-miner-2027 | amount_display.es | text | text |
| utep-future-miner-2027 | opens_month | null | `10` |
| utep-future-miner-2027 | grade_levels | null | `["hs_senior"]` |
| utep-future-miner-2027 | requirements.citizenship | null | `not_required` |
| utep-future-miner-2027 | requirements.other.en | text | text |
| utep-future-miner-2027 | requirements.other.es | text | text |
| utep-future-miner-2027 | summary.en | text | text |
| utep-future-miner-2027 | summary.es | text | text |
| utep-future-miner-2027 | notes.en | text | empty |
| utep-future-miner-2027 | notes.es | text | empty |
| utep-future-miner-2027 | translation_reviewed | `true` | `false` |
| utep-future-miner-2027 | last_verified | `2026-11-09` | `2026-12-27` |
| el-paso-community-foundation | residency | `el_paso_county` | null |
| el-paso-community-foundation | summary.en | text | text |
| el-paso-community-foundation | summary.es | text | text |
| el-paso-community-foundation | notes.en | text | text |
| el-paso-community-foundation | notes.es | text | text |
| el-paso-community-foundation | translation_reviewed | `true` | `false` |
| el-paso-community-foundation | last_verified | `2026-11-09` | `2026-12-27` |
| firstlight-graduating-seniors-2027 | residency | `national` | `el_paso_county` |
| firstlight-graduating-seniors-2027 | summary.en | text | text |
| firstlight-graduating-seniors-2027 | summary.es | text | text |
| firstlight-graduating-seniors-2027 | translation_reviewed | `true` | `false` |
| firstlight-graduating-seniors-2027 | last_verified | `2026-11-09` | `2026-12-27` |
| hagan-scholarship-2027 | eligible_institutions | null | `["UTEP", "New Mexico State University"]` |
| hagan-scholarship-2027 | institutions_list_url | null | `https://haganscholarships.org/universities/` |
| hagan-scholarship-2027 | degree_types | null | `["bachelor"]` |
| equitable-excellence-2027 | categories | `["merit", "need_based"]` | `["need_based"]` |
| equitable-excellence-2027 | eligible_institutions | null | `[]` |
| equitable-excellence-2027 | degree_types | null | `["associate", "bachelor"]` |
| dr-juan-andrade-jr-2027 | categories | `["need_based"]` | `["need_based", "demographic"]` |
| dr-juan-andrade-jr-2027 | residency | `national` | null |
| dr-juan-andrade-jr-2027 | eligible_institutions | null | `[]` |
| dr-juan-andrade-jr-2027 | degree_types | null | `["associate", "bachelor"]` |
| dr-juan-andrade-jr-2027 | demographics | null | `["hispanic"]` |
| dr-juan-andrade-jr-2027 | notes.en | text | text |
| dr-juan-andrade-jr-2027 | notes.es | text | text |
| jfk-profile-in-courage-essay-2027 | grade_levels | null | `["hs_freshman", "hs_sophomore", "hs_junior", "hs_senior"]` |
| army-rotc-scholarship-2027 | residency | `national` | null |
| army-rotc-scholarship-2027 | eligible_institutions | null | `["UTEP", "New Mexico State University"]` |
| army-rotc-scholarship-2027 | institutions_list_url | null | `https://www.goarmy.com/careers-and-jobs/find-your-path/army-officers/rotc/find-schools` |
| army-rotc-scholarship-2027 | fields_of_study | null | `[]` |
| hispanic-scholarship-consortium-2027 | last_verified | `2026-11-17` | `2026-12-27` |

65 values. No other value changed.

## Counts after the change

An entry can be in more than one category.

| Category | Entries |
|---|---|
| merit | 8 |
| need_based | 7 |
| demographic | 3 |
| regional | 2 |
| first_gen | 1 |
| field_specific | 1 |

| Residency | Entries |
|---|---|
| national | 7 |
| `null` (no stated rule) | 4 |
| texas | 2 |
| el_paso_county | 1 |

First-gen is thin: only APIA. Need-based is close to merit.

**Final check, December 27, 2026.** A fresh agent compared the first 57 changed values with this file and found no mismatch. It opened the links for five random values and found every quote: Amazon citizenship, Taco Bell colleges, Hagan college list, UTEP amount and UTEP citizenship.

**Later the same day, by Ian's decision:** UTEP's summary wording changed again, and deadline times moved to El Paso time on Dr. Juan Andrade Jr., Regions, Taco Bell, El Paso Community Foundation and APIA. All five dates fall in winter, so El Paso is one hour behind Central, two behind Eastern and one ahead of Pacific. No other entry gives a time. The table above includes these changes.

**Spanish checks, December 27, 2026.** One fresh agent read only the Spanish. Another translated it back to English without seeing the original. Eligibility, citizenship, amounts, deadlines and requirements matched. Ian approved four rewordings: two on UTEP, one on El Paso Community Foundation and one on FirstLight. Two more fresh agents then checked those three entries again, and two others checked the El Paso times and UTEP's summary. Those last two led to two final rewordings, approved by Ian: UTEP's Presidential Scholarship in Spanish, and the day in Dr. Juan Andrade Jr.'s closing time in both languages. No agent read those two after the change.
