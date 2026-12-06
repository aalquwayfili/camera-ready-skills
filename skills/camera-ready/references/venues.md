# Venue submission rules

## Contents

- NeurIPS
- ICML
- ICLR
- ACL / EMNLP / NAACL via ACL Rolling Review
- CVPR
- ICCV / ECCV
- AAAI
- KDD
- COLM
- TMLR
- Common core
- Where venues differ most

Read on **6 December 2026**, then re-checked the same day by a second, independent pass that downloaded each official page and matched the wording against the raw page text. Every line comes from an official page opened that day; the URL is on the line or in the block's source list. Lines where the re-check changed a rule or added one are marked **[re-check]**; smaller wording fixes, and the rewritten sentences in the two summary sections at the end, are not marked. Every change, marked or not, is listed with its reason in `venues_changes.md`.

How to read this file:

- Text in "quotes" is the page's own wording (matched against the downloaded page text in the re-check); text without quotes is a summary of the page. **Check the live page before relying on a line for a real submission.**
- "not found" means the pages opened did not state it. It does not mean the rule is absent.
- Rules change every year. Each block names the year of the page read.
- Dates are "as published on 6 Dec 2026". Each is tagged (past) or (upcoming) relative to that day.

Source keys used below are defined at the top of each block.

---

## NeurIPS (page read: NeurIPS 2026; no NeurIPS 2027 page yet: https://neurips.cc/Conferences/2027, /2027/CallForPapers and /2027/Dates all returned 404 on re-check, and a web search found no official 2027 call)

Sources: [CFP] https://neurips.cc/Conferences/2026/CallForPapers · [HB] https://neurips.cc/Conferences/2026/MainTrackHandbook · [Dates] https://neurips.cc/Conferences/2026/Dates · [Pos] https://neurips.cc/Conferences/2026/CallForPositionPapers · [ED] https://neurips.cc/Conferences/2026/CallForEvaluationsDatasets

1. Page limit: "The main text of a submitted paper is limited to nine content pages, including all figures and tables." Not counted: "Additional pages containing references, optional technical appendices and mandatory paper checklist". [HB]
2. Required: the NeurIPS paper checklist from the template ("authors are required to complete the paper checklist included in the paper template"); the handbook's "suggested order" for the single PDF is paper, references, appendices, then the checklist. No acknowledgments at submission. All authors need an OpenReview profile by the abstract deadline. [HB] [CFP]
3. Appendix: in the same single PDF, after references. Code/data may go in a separate ZIP up to 100MB; main PDF max 50MB. Reviewers: "You are not required to read it, but you are welcome to." Supplementary is due with the full paper (same deadline). [HB] [CFP]
4. Anonymity: double-blind; "All submissions must be anonymized and may not contain any identifying information". Preprints allowed: authors "may submit anonymized work to NeurIPS that is already available as a preprint (e.g., on arXiv) without citing it." A preprint that uses the NeurIPS style must use the "preprint" option, not "final". **[re-check]** "The public versions of the submission should not say "Under review at NeurIPS" or similar." "aggressive advertising of papers under submission may be deemed a violation." [HB]
5. Desk rejection: "Submissions that violate the NeurIPS style (e.g., by decreasing margins or font sizes) or page limits may be desk rejected."; anonymity violations; dual submission; "Irrelevant or duplicate papers risk desk rejection from all tracks."; grossly negligent reviewing by an author-reviewer (last-resort sanction). [HB] [CFP]
6. LLM use: disclose only when it is "an important, original, or non-standard component of the approach", in the experimental setup section. Spell check, grammar help and basic code assistance need no note. "agents and LLMs cannot be authors." Prompt injection "is strictly prohibited." Authors are responsible for all text, figures, and references; the handbook says hallucinated citations violate the NeurIPS Code of Conduct. [HB]
7. Camera-ready: "you will be allowed an additional content page for the camera-ready version" (so 10). A paragraph-length lay summary is also required for accepted papers. [HB]
8. Other tracks: Position papers follow the main format with "a 9-page limit and preparation for double-blind review", and "No checklist is required for Position Papers." [Pos]. Evaluations & Datasets follows the main-track call for format; double-blind by default with a single-blind option when data cannot be anonymized; Croissant metadata required; data and code must be hosted and reachable at submission ("Non-compliance justifies the desk rejection of the paper."). [ED]. "there will be no possibility to switch tracks or types" [CFP]
9. Reviewing duties: authors who are reviewers do not see their own reviews until their assigned reviews are done. A per-author submission cap: not found. [HB]
10. Time zone: AoE. Dates (all past): abstract 4 May 2026, full paper + supplementary 6 May 2026, notification 24 Sep 2026, camera-ready 6 Nov 2026. [Dates] NeurIPS 2027 dates: not found.

---

## ICML (page read: ICML 2027)

Sources: [CFP] https://icml.cc/Conferences/2027/CallForPapers · [AI] https://icml.cc/Conferences/2027/AuthorInstructions · [Gen] https://icml.cc/Conferences/2027/UseOfGenerativeAIByAuthors

1. Page limit: "8 pages for the main paper, with unlimited pages for references, the impact statement, and appendices." The AI Disclosure Statement also does not count. [CFP] [AI]
2. Required: (a) impact statement, "Authors are required to include a statement of the potential broader impact of their work", in a separate section at the end, "(co-located with Acknowledgements, before References)" [CFP]; the camera-ready instructions say it is "not mandatory for position papers" [AI]. (b) "All submissions must include an AI Disclosure Statement." [CFP]. Placement wording differs between pages: "in an unnumbered section next to the Acknowledgements and Impact Statement, before the References" [AI] versus "at the end of the paper, before or after the references" [Gen]. Putting it before the references satisfies both.
3. Appendix: same PDF, "unlimited appendices are allowed in the main submission file". Extra files optional as Supplementary Material; "There is no separate deadline for Supplementary Material". Material critical to evaluation must be in the main body. Submission PDF max 50MB. [AI]
4. Anonymity: double-blind; "All submissions must be anonymized". arXiv allowed, but "under no circumstances should the work be advertised as an ICML submission at any time during the review period". **[re-check]** If a non-anonymized version is or will be online, "the submitted version must not refer to the non-anonymized version." [CFP]
5. Desk rejection: "any submission whose main body goes over the 8 page limit will be automatically rejected."; "All submissions must be anonymized and follow the required format; otherwise, they will automatically be rejected."; breaking the reciprocal-reviewing or quota rules. [AI] [CFP]
6. LLM use: "Authors must disclose any substantive use of generative AI tools in conducting the research or preparing the submission." "Routine editorial assistance does not need to be disclosed." Undisclosed use may lead to "desk rejection in serious cases". "Generative AI systems may not be listed as authors." [Gen] **[re-check]** Prompt injection: the call's ethics list says "Prompt injection is forbidden." [CFP] (The earlier "not found" was wrong: the rule is on the call page, not on the generative-AI page.)
7. Camera-ready: "The final versions of accepted papers will be allowed one extra page for the main paper." (9 pages). US letter size. No camera-ready supplementary material. A lay summary is required. [CFP] [AI]
8. Position papers: "submitted through the main track by selecting "Position Paper" as the Contribution Type" (same limits). [CFP]
9. Reviewing duties: "Each submission must designate one of its authors as reciprocal reviewer". A person may be reciprocal reviewer for "at most 6 submissions." "No author may appear on more than 20 submissions." Each author may be on at most one submission with no eligible reciprocal reviewer; an author who is not eligible as reciprocal reviewer may appear on "at most 2 submissions." Authors with 3 or more submissions must serve on the program committee. Breaches are desk rejected. [CFP]
10. Time zone: AoE. The call says updates to the submission process (not the format) are announced by 15 Dec 2026, so this block may change. Dates: OpenReview accounts suggested by 31 Dec 2026 (upcoming); submission site opens 8 Jan 2027 (upcoming); abstract 14 Jan 2027 (upcoming); full paper 22 Jan 2027 (upcoming); first-stage rejections by 23 Feb 2027 (upcoming); decisions 3 May 2027 (upcoming); camera-ready 28 May (upcoming). Author list is locked after the abstract deadline (reordering only). "In no circumstances will extensions be given." [CFP] [AI]

---

## ICLR (page read: ICLR 2027; no ICLR 2028 page, https://iclr.cc/Conferences/2028 returned 404)

Sources: [CFP] https://iclr.cc/Conferences/2027/CallForPapers · [AG] https://iclr.cc/Conferences/2027/AuthorGuidelines · [AIP] https://iclr.cc/Conferences/2027/AIPolicyForAuthors

1. Page limit: "the main text should be 9 pages or fewer." Not counted: references, appendices, ethics statement, reproducibility statement, AI use statement, acknowledgements. [AG]
2. Required: an AI use statement ("Required: AI use statement"), outside the page limit. Optional: ethics statement (at most 1 page, before references) and reproducibility statement (strongly encouraged, before references). [AG]
3. Appendix: after the references in the same PDF, or as a separate file ("Either is allowed"). "reviewers are not required to read the appendix." Supplementary review is encouraged, not required. Supplementary deadline is the same as the paper. [AG]
4. Anonymity: double-blind. arXiv allowed: "Submission of the paper to archival repositories such as arXiv is allowed during the review period." Own arXiv papers, if cited, are cited in third person. [AG] [CFP]
5. Desk rejection: "Papers with main text beyond the page limit will be desk-rejected."; "Any paper where author identity is revealed in either the main text or the supplementary material will be desk rejected."; dual submission; placeholder abstracts (removed); a full paper that reads as a different paper from its abstract; reciprocal-reviewing failures; over-quota submissions (excess picked at random); wrong OpenReview profile information. [AG]
6. LLM use: "We ask that authors explicitly state how they used LLMs in their submission", in the paper and in the submission form. Disclosure is required for uses such as generating synthetic data, developing theory, implementing methods, interpreting results; recommended for editing, figures, references, brainstorming. LLM-caused falsehoods or plagiarism count as an ethics violation that "might lead to desk rejection of the paper." A rule on prompt injection: not found. [AIP]
7. Camera-ready: "the page limit will be increased to 10 pages" for the rebuttal and camera-ready versions. [AG]
8. Other tracks: not found on the pages opened.
9. Reviewing duties: "All authors who are on 3 or more papers must serve as a reviewer for at least 6 papers." Each submission needs an author registered to review at least 3 papers. "No author may appear as a co-author on more than 20 papers." At most one paper per author with no eligible reciprocal reviewer. [AG]
10. Time zone: AoE ("all times are UTC-12h"). Dates: abstract 18 Sep 2026 (past); paper 25 Sep 2026 (past); decisions 16 Dec 2026 (upcoming); camera-ready instructions mid-February 2027 (upcoming). [CFP] [AG] ICLR 2028: not found.

---

## ACL / EMNLP / NAACL via ACL Rolling Review (pages read: ARR call as live on 6 Dec 2026; ACL 2027, NAACL 2027, EMNLP 2026 calls; no EMNLP 2027 call found, https://2027.emnlp.org/ did not resolve)

Sources: [ARR] https://aclrollingreview.org/cfp · [ARR-A] https://aclrollingreview.org/authors · [ARR-D] https://aclrollingreview.org/dates · [ACL27] https://www.aclweb.org/portal/content/acl-2027-first-call-papers, https://2027.aclweb.org/ and (added on re-check) the full call at https://2027.aclweb.org/calls/main/ · [NAACL27] https://2027.naacl.org/calls/main_conference_papers/ · [EMNLP26] https://2026.emnlp.org/calls/main_conference_papers/

1. Page limit: long papers "up to eight (8) pages of content"; short papers "up to four (4) pages of content". Not counted: references, the Limitations section, an ethics section placed at the end, appendices. [ARR]
2. Required: a section titled "Limitations", at the end before the references ("Papers without a limitations section will be desk rejected."). The Responsible NLP Checklist, a separate form due at most 48 hours after the deadline ("incorrect, incomplete or misleading information in the checklist can result in desk rejection"). Ethics section: encouraged, not required. [ARR] [ARR-D]
3. Appendix: same PDF, "Appendices should come after the references in the submitted pdf." "reviewers are not required to consider material in appendices." Appendices must keep the two-column format. Software and data as separate anonymized archives; links to Google Drive, Dropbox and the like are not accepted. [ARR]
4. Anonymity: double-blind; no names or affiliations. "there is no anonymity period or limitation on posting or discussing non-anonymous preprints". Preprint status is declared at submission; choosing the binding "no non-anonymous preprint" option and then posting one is "under the penalty of desk rejection". [ARR] [ARR-A]
5. Desk rejection: over length; missing Limitations; format or anonymity violations; dual submission; wrong or misleading checklist; appendices not in two-column format; key material moved to the appendix to dodge the limit; made-up citations ("hallucitations"); not acknowledging an earlier ARR version of the paper; "Submissions with prompt injections intended to manipulate generative tools will be desk rejected." **[re-check]** Also: submissions that clearly miss the quality bar can be desk rejected without full review if two chairs agree. [ARR] [ARR-A]
6. LLM use: generative AI use "for writing or coding, as well as its scope, must be disclosed in the Responsible NLP Checklist", with details in Acknowledgements. Pure language help and proofreading need no disclosure. Generative tools cannot be authors. [ARR]
7. Camera-ready: set by the venue. ACL 2027: "Upon acceptance, long papers will be given one additional page of content (i.e. up to 9 pages)", short papers up to 5. NAACL 2027 and EMNLP 2026 give the same one extra page. [ACL27] [NAACL27] [EMNLP26]
8. Variants: short papers (4 pages) as above. Accepted papers not chosen for the main conference are considered for Findings. The author list cannot change at commitment. [ACL27]
9. Reviewing duties (from the October 2026 cycle): "Submissions will only be guaranteed review if they contribute a qualified service contributor" (the word "qualified" is a link on the page). One person can be service contributor on at most 2 submissions and must fill the registration form within 48 hours after the deadline. Others go to a lottery: "Submissions not selected for review via lottery will be desk rejected." All authors need complete OpenReview profiles (ORCID, affiliations, conflicts) within 1 week of the deadline; the submitting author needs one by the deadline. **[re-check]** Per-author caps: the call's notice says "There are now caps on maximum submissions by a single author (20) and first or joint-first authors (5)". [ARR] [ARR-D] The pages do not fully agree on wording: [ARR-A] says "There is no longer compulsory reviewer registration for all authors.", while [NAACL27] lists a "Reviewer registration deadline for ALL authors" on 12 Oct 2026 and the [ARR-D] table lists 14 Oct for the October cycle. Check the cycle's own call.
10. Time zone: the ARR pages opened do not state one; the venue calls say 11:59 PM UTC-12 (AoE). [ACL27] [NAACL27] [EMNLP26] Dates: ARR October 2026 cycle deadline 12 Oct 2026 (past), NAACL 2027 commitment 23 Dec 2026 (upcoming), NAACL notification 10 Feb 2027 (upcoming), camera-ready 3 Mar 2027 (upcoming) [NAACL27] [ARR-D]. ACL 2027: ARR deadline 4 Jan 2027 (upcoming); commitment, notification, camera-ready listed as TBA/TBD [ACL27]. EMNLP 2026 used the 25 May 2026 cycle (past) [EMNLP26]. EMNLP 2027: not found. Withdrawing more than 48 hours after a deadline blocks resubmission in the next cycle [ARR-A] [ARR].

---

## CVPR (page read: CVPR 2027)

Sources: [AG] https://cvpr.thecvf.com/Conferences/2027/AuthorGuidelines · [Dates] https://cvpr.thecvf.com/Conferences/2027/Dates · [CFP] https://cvpr.thecvf.com/Conferences/2027/CallForPapers

1. Page limit: "Papers are limited to eight pages, including figures and tables, in the CVPR style." "Additional pages containing only cited references and the mandatory LLM Usage Statement are allowed." [AG]
2. Required: "Every submission must include a section titled "LLM Usage Statement" after the main text and before the references." Complete OpenReview profiles and author enrollment by the abstract deadline. [AG]
3. Supplementary: a separate optional upload; "Reviewers will be encouraged to look at it, but are not obligated to do so." Its own deadline, one week after the paper (23 Nov 2026) [Dates]. A rule on appendices inside the main PDF: not found (only references and the LLM statement may go past page 8). [AG]
4. Anonymity: double-blind. arXiv posting is allowed. Do not say the paper is under submission to CVPR, and no media coverage that mentions CVPR before acceptance. "To preserve anonymity, you cannot cite your public codebase." [AG]
5. Desk rejection: wrong template; more than eight pages; missing LLM Usage Statement; non-anonymous content; incomplete profiles or enrollment; external links that add content; dual submission; plagiarism; prompt injection; made-up content (including citations to work that does not exist); more than 25 submissions; highly irresponsible reviewing by an author; papers that cannot be meaningfully reviewed. Decisions cannot be appealed. [AG]
6. LLM use: the statement must disclose any use in research or writing, "including for editing and grammar", name the tools, and say which parts were affected. If none: "No LLMs or generative AI tools were used in this work". "LLM use is not, in itself, a positive or negative factor in review". "LLM should not be listed as an author". The camera-ready version must also disclose AI-generated content in the Acknowledgments. [AG]
7. Camera-ready page allowance: not found (author guidelines, dates page and call all checked).
8. Other tracks: a Findings Track with separate proceedings exists; its detailed rules were not yet published on the page read. [AG]
9. Reviewing duties: "we expect all authors to be willing to serve as reviewers if asked." Authors are added to the reviewer pool unless exempted. "Each author may submit at most 25 papers." At most one paper per author with no eligible reciprocal reviewer. [AG]
10. Time zone: AoE. Dates: paper registration 10 Nov 2026 (past); submission 16 Nov 2026 (past); supplementary 23 Nov 2026 (past); reviews released 25 Jan 2027 and rebuttal 25 Jan to 1 Feb 2027 (upcoming); final decisions 25 Feb 2027 (upcoming). **[re-check]** Main-conference camera-ready date: not found. The 23 Apr 2027 date on the dates page is listed under Workshops ("Accepted Archival Paper Camera Ready Submission"), not under Paper Submissions; the call for papers also lists no camera-ready date. [Dates] [CFP]

---

## ICCV / ECCV (pages read: ECCV 2026 policies; ICCV 2025 guidelines, because ICCV 2027 has a site but no author guidelines or paper dates yet: https://iccv.thecvf.com/Conferences/2027/AuthorGuidelines and /2027/CallForPapers returned 404 on re-check; no ECCV 2028 page, https://eccv.ecva.net/Conferences/2028 returned 404)

Sources: [ECCV] https://eccv.ecva.net/Conferences/2026/SubmissionPolicies · [ECCV-FAQ] https://eccv.ecva.net/Conferences/2026/FAQs · [ECCV-G] https://eccv.ecva.net/Conferences/2026/AuthorGuide (submission guide; adds no rules beyond the policies page) · [ECCV-D] https://eccv.ecva.net/Conferences/2026/Dates · [ECCV-H] https://eccv.ecva.net/ (news items) · [ICCV25] https://iccv.thecvf.com/Conferences/2025/AuthorGuidelines · [ICCV25-D] https://iccv.thecvf.com/Conferences/2025/Dates · [ICCV25-C] https://iccv.thecvf.com/Conferences/2025/CallForPapers · [ICCV27] https://iccv.thecvf.com/Conferences/2027/Dates and https://iccv.thecvf.com/Conferences/2027

ECCV 2026:

1. Page limit: "Papers are limited to 14 pages, including figures and tables, in the LNCS style of Springer." "Additional pages containing only cited references are allowed." [ECCV]
2. Required: complete OpenReview profiles and an author enrollment form. A required statement or checklist: not found. Acknowledgements are not permitted in the submitted paper. [ECCV] [ECCV-FAQ]
3. Supplementary: separate upload, due one week after the paper. "Note that no Appendices are permitted in the main submission." It may not contain results from an improved method or a corrected paper. Reviewers are "not obligated" to read it. [ECCV]
4. Anonymity: double-blind; no identifying links in the paper or supplementary. arXiv preprints are not counted as publications. **[re-check]** Posting on arXiv is explicitly allowed: "Can I post my submission on arXiv? A. Yes. But you cannot label it as an ECCV submission, otherwise this would be at risk of desk rejection." [ECCV-FAQ] The publicity rule covers only work identified as an ECCV submission: "Any work explicitly identified as an ECCV submission cannot be discussed with the media and cannot be advertised and discussed on social media until the final decision is released to authors." [ECCV] The FAQ says the policy "does not prevent authors from discussing their paper with the media or on social media as long as the authors do not explicitly state that the paper will be/has been submitted to ECCV 2026". Do not cite your public codebase. [ECCV-FAQ]
5. Desk rejection: "Papers that are not properly anonymized, do not use the template, or have more than 14 pages (excluding references)" may be rejected without review; altered margins, font or formatting; incomplete author profiles; wrong conflict information; prompt injection; citations to material that does not exist; labelling a preprint as an ECCV submission. [ECCV] [ECCV-FAQ]
6. LLM use: "Authors may use any tools they find productive in preparing a paper", and they are responsible for the entire content. A disclosure requirement: not found. [ECCV] [ECCV-FAQ]
7. **[re-check]** Camera-ready page allowance: one extra page. The ECCV site's 23 June news item says "The page limit will be 15 pages (yes, it is 1 more than in the initial submission), excluding cited references. Please place acknowledgments on page 15." [ECCV-H] 8. Other tracks: not found.
9. Reviewing duties: "we expect all authors to be willing to serve as reviewers if asked to do so." Authors are added to the reviewer pool unless exempted. A per-author cap: not found. [ECCV]
10. Time zone: **CET, not AoE** (submission deadlines at 11:00 PM CET; the camera-ready deadline, 30 Jun 2026, was AoE). Dates (all past): registration 26 Feb 2026, paper 5 Mar 2026, supplementary 12 Mar 2026, decisions 17 Jun 2026. [ECCV] [ECCV-D] ECCV 2028: not found.

ICCV 2025 (older page; rules may change for 2027):

1. "Papers are limited to eight pages, including figures and tables, in the ICCV style." References extra. [ICCV25]
3. Supplementary optional, same deadline as the paper; reviewers "are not obligated" to read it. [ICCV25]
4. Double-blind; arXiv posting allowed; do not cite your own public codebase. [ICCV25]
5. "Papers that are not properly anonymized, or do not use the template, or have more than eight pages (excluding references) will be rejected without review." Also missing OpenReview profiles and citations to material that does not exist. [ICCV25]
6. "Authors may use any tools they find productive in preparing a paper, but must be aware that they are responsible for any misrepresentation, factual inaccuracy or plagiarism in their paper." [ICCV25]
9. "Every author is required to serve as a reviewer (unless they hold another role in ICCV 2025)." "The maximum number of submissions per author is limited to 25 papers." [ICCV25]
10. ICCV 2027 paper deadlines: not found (the 2027 dates page lists only workshop and demo dates; conference 3 to 7 Oct 2027, Hong Kong). [ICCV27] **[re-check]** Time zone used in 2025: Hawaii time, not AoE (paper registration "Mar 03 '25 11:59 PM HST", submission "Mar 07 '25 11:59 PM HST"; the 2025 call says "March 7th, 2025 11:59pm HST"). [ICCV25-D] [ICCV25-C] Items 2, 7, 8: not found.

---

## AAAI (page read: AAAI-27; no AAAI-28 page, https://aaai.org/conference/aaai/aaai-28/ returned 404)

Sources: [Main] https://aaai.org/conference/aaai/aaai-27/main-technical-track-call/ · [SI] https://aaai.org/conference/aaai/aaai-27/submission-instructions/ · [RP] https://aaai.org/conference/aaai/aaai-27/review-process/ · [Pol] https://aaai.org/conference/aaai/aaai-27/policies-aaai-27-authors/ · [Pub] https://aaai.org/conference/aaai/aaai-27/paper-publication-and-conference-attendance/ · [AIA] https://aaai.org/conference/aaai/aaai-27/aia-call/ · [PubPol] https://aaai.org/aaai-publications/aaai-publication-policies-guidelines/ (linked from the call) · [Kit] https://aaai.org/authorkit27/ (file AnonymousSubmission2027.tex)

1. Page limit: "Submissions are limited to 7 pages of main content, with a maximum total length of 9 pages." "Any pages beyond page 7 are reserved exclusively for references." An ethics statement, if any, must fit inside the 7 pages. Appendices inside the paper "count towards page limits". [Main] [SI] [Kit]
2. Required: "All authors must complete a reproducibility checklist", uploaded separately from the paper. [Main] [SI]
3. Supplementary: separate upload (technical supplement, multimedia, code and data), due 3 days after the paper. "reviewers are not required to review this material." "Any material critical to the evaluation of the paper should be included in the main body of the paper." [Main]
4. Anonymity: "AAAI-27 reviews are double blind". Write "Anonymous Submission" as the author; leave out acknowledgements. "Preprint servers (such as arXiv) and non-archival workshops are permitted." The submission must not point to the non-anonymous version, and the posted version must not say it was submitted to AAAI-27. [RP] [SI] [Kit]
5. Desk rejection: papers that reveal author identity (may be summarily rejected); abstracts that change substantially between the two deadlines; placeholder titles or abstracts (deleted); overlapping submissions; ethics violations including plagiarism, references that do not exist, and prompt injection. Changing the style file is forbidden. [SI] [RP] [Pol] [Kit]
6. LLM use: "Authors may judiciously use generative AI tools"; "authors remain fully responsible for all submitted material". **[re-check]** Disclosure: the AAAI Publications Policies page that the call links to says "the use of any AI system in the development of an AAAI-affiliated publication is only allowed if its role is properly documented in the manuscript", and that an AI system "does not satisfy the criteria for authorship" and "cannot be used as a citable source". [PubPol] (The earlier "not found" was wrong: the rule is on the linked policy page, not on the AAAI-27 pages.) Note: each paper also gets one AI-generated review that carries no score. [Pol] [Main]
7. **[re-check]** Camera-ready: no free extra page. "Accepted papers (Main Technical Track) will be allocated 7 pages in the proceedings plus up to 2 acknowledgement/references pages." "Authors have the option to purchase up to two additional pages to include additional technical content in the published proceedings at a cost of $300 per page." [Pub]
8. Other tracks: AI for Social Impact and AI Alignment special tracks. **[re-check]** The AI Alignment call states the same limit ("limited to 7 pages of main content, with a maximum total length of 9 pages") and its own schedule: abstracts 14 Aug 2026 (past), papers 21 Aug 2026 (past), camera-ready 14 Dec 2026 (upcoming). [AIA] A page limit on the AI for Social Impact call: not found. [Main]
9. Reviewing duties: "All qualified authors are required to be available to review (light load), unless extenuating circumstances apply." "Authors may be listed on at most 10 AAAI-27 submissions." (the submission instructions say this combined limit of 10 excludes the AI Alignment and AI for Social Impact tracks). Authors cannot be added after submission. [Main] [SI]
10. Time zone: UTC-12 (AoE), 11:59 PM. Dates: abstracts 21 Jul 2026 (past); full papers 28 Jul 2026 (past); supplementary 31 Jul 2026 (past); final notification 30 Nov 2026 (past); camera-ready 14 Dec 2026 (upcoming). Two-phase review: weak papers are rejected after phase 1 with no author response. [Main] [RP] AAAI-28: not found.

---

## KDD (page read: KDD 2027 Research Track, first cycle; no second-cycle call page found on the site or by search)

Sources: [KDD] https://kdd2027.kdd.org/research-track-call-for-papers/ · [KDD-FAQ] https://kdd2027.kdd.org/frequently-asked-questions/ · [KDD-ADS] https://kdd2027.kdd.org/applied-data-science-ads-track-call-for-papers/ · [KDD-DB] https://kdd2027.kdd.org/datasets-and-benchmarks-track-call-for-papers/ · [KDD-AI4S] https://kdd2027.kdd.org/ai4sciences-track-call-for-papers/

1. Page limit: "8 (eight) content pages as main paper, followed by references and an optional Appendix that has no page limits." Single PDF. [KDD]
2. Required form or checklist: not found. Resubmissions from the previous cycle must be declared and carry a one-page summary of changes as the first page (not counted in the 8 pages). [KDD]
3. Appendix: same PDF, same format. "The first 8 pages should be self-contained, since reviewers are not required to read past that." Rebuttals cannot contain links. [KDD]
4. Anonymity: double-blind. "Authors may submit anonymized work that is already available as a preprint (e.g., on arXiv or SSRN) without citing it." [KDD]
5. Desk rejection: "Papers in violation of these formatting requirements will be desk-rejected."; large title or abstract changes; placeholder abstracts; incomplete OpenReview profile; papers past the per-author limit; submissions that "do not view or print properly". [KDD]
6. LLM use: follows ACM authorship policy; every author takes responsibility for the whole paper. An author-side disclosure rule on this page: not found. [KDD] **Not confirmed on re-check:** what the ACM policy requires of authors. The call defers to two ACM pages (https://www.acm.org/publications/policies/new-acm-policy-on-authorship and https://www.acm.org/publications/policies/frequently-asked-questions); both returned 403 to every attempt, so they were not read. Do not treat KDD as having no disclosure rule: read the ACM policy.
7. Camera-ready: accepted papers get "12 pages, of which 9 are content pages"; references and appendix together are then limited to 3 pages. [KDD]
8. Other tracks: Applied Data Science, Datasets & Benchmarks, AI for Sciences exist. No transfers between tracks. [KDD] **[re-check]** From the track calls: all three state the same 8 content pages (AI for Sciences: "8 (or 2) content pages") and all three are single-blind, with author names listed. AI for Sciences also requires two sections: "a separate section titled Limitations and Ethical Considerations" and "a separate section titled Generative AI Usage in the paper, disclosing any usage of generative AI through the whole process of the research." [KDD-ADS] [KDD-DB] [KDD-AI4S]
9. Reviewing duties: "Every submission must nominate at least one author who is a qualified reviewer". Authors on 3 or more papers may be signed up as reviewers. Limit of 7 submissions per author per cycle. [KDD]
10. Time zone: "All deadlines are end-of-day in the Anywhere on Earth (AoE) time zone." Dates, cycle 1 (all past): abstract 19 Jul 2026, paper 26 Jul 2026, notification 14 Nov 2026. Cycle 2 dates: not found (the call mentions a "February 2027 deadline" and the FAQ lists its notification as "exact date to be confirmed"). [KDD] [KDD-FAQ]

---

## COLM (page read: COLM 2026; no later call found: https://colm.cc/Conferences/2027 returned 404 and a web search found no COLM 2027 call)

Sources: [CFP] https://colm.cc/Conferences/2026/CallForPapers · [AG] https://colm.cc/Conferences/2026/AuthorGuide · [SI] https://colm.cc/Conferences/2026/SubmissionInstructions · [FAQ] https://colm.cc/FAQ

1. Page limit: "There is a strict upper limit of 9 pages for the main text of the submission, with unlimited additional pages for citations." Optional ethics statement, reproducibility statement, and acknowledgments do not count (each at most 1 page). [CFP]
2. Required: authors must read and acknowledge the Code of Ethics at submission. Other statements are optional. [AG]
3. Appendix: after the bibliography, any length; "reviewers are not required to read the appendix." Single file encouraged; code/data zip up to 50 MB. [CFP] [AG]
4. Anonymity: double-blind; no acknowledgments or identifying links in the submission. [CFP] **[re-check]** Preprint policy (on the FAQ page): "Non-anonymous preprints (on arXiv, social media, websites, etc.) are permitted." The FAQ recommends the template's "preprint" option, and says authors may submit work "that is already available as a preprint (e.g., on arXiv) without citing it". [FAQ]
5. Desk rejection: an explicit list was not found. Placeholder abstracts are removed; papers under review elsewhere are barred. [CFP] **[re-check]** The submission instructions add: after the abstract deadline, "Making major changes is grounds for desk rejection", and "usage of LLMs in a way that undermines scientific credibility of the paper will lead to rejection". [SI]
6. LLM use: "use of LLMs should be disclosed in the submitted paper, except for minor usage in paper writing or code implementation." COLM follows arXiv's guidelines on generative AI. [CFP] [AG]
7. **[re-check]** Camera-ready allowance: one extra page. "COLM will allow authors of accepted papers to add an extra page to the camera ready to add content following the reviewers and AC feedback." [FAQ] 8. Other tracks: none; the FAQ says COLM 2026 has no separate short-paper track and no position-paper track. [FAQ]
9. Reviewing duties: "Each submission is expected to contribute a reviewer to the pool." "Any author with 4 or more submissions will automatically be added to the reviewer pool". Cap of 25 submissions per author. [CFP]
10. Time zone: "All deadlines are 23:59 AoE (anywhere on earth)". Dates (all past): abstract 26 Mar 2026, paper 31 Mar 2026, decisions 8 Jul 2026. [CFP] COLM 2027: not found.

---

## TMLR (journal; pages read as live on 6 Dec 2026)

Sources: [Home] https://jmlr.org/tmlr/ · [AG] https://jmlr.org/tmlr/author-guide.html · [EP] https://jmlr.org/tmlr/editorial-policies.html · [Sub] https://jmlr.org/tmlr/submissions.html · [FAQ] https://jmlr.org/tmlr/faq.html

1. Length: "Submissions may be any length, but a paper's length should be justified by its content". Unusually long papers may be reviewed more slowly (the FAQ puts the line at a main body over 12 pages). A fixed page limit: not found. [AG] [FAQ]
2. Required: the TMLR style file and template ("these are mandatory"). A Broader Impact Statement only "If their work carries a significant risk of harm". [Sub] [AG]
3. Appendix: in the PDF after the references. Supplementary up to 100MB, PDF or ZIP, anonymized. Reviewers decide whether to read either. [AG]
4. Anonymity: "TMLR uses a double blind review process and submissions must be anonymized." "Authors are also allowed to upload their submissions to arXiv or other preprint servers at any time". Do not link to a version with names. [AG]
5. Desk rejection: an action editor "may reject it immediately" for being out of scope, poor quality, or for format violations. "Any changes to the stylefile or template that alters the formatting, font, or layout of the manuscript may result in rejection without review." [EP] [Sub]
6. LLM use: "LLMs may be used as general-purpose assistive tools." "LLMs are not eligible for authorship." [EP] **[re-check]** Disclosure: the FAQ requires it. On using ChatGPT or other LLM systems to assist in writing: "we also require that authors mention explicitly in their submission that they have used this tool, as a footnote on the first page." [FAQ] (The earlier "not found" was wrong: the rule is on the FAQ page, not on the editorial-policies page.)
7. Camera-ready: required after acceptance, checked by the action editor, with a link to the review page. Page allowance: not applicable. [EP]
8. Variants: certifications (Outstanding, Featured, Reproducibility, Survey; also J2C and Expert). No expanded versions of conference papers. [EP] **[re-check]** The FAQ says: "As of September 1, 2026, TMLR no longer considers survey papers for review." [FAQ]
9. Reviewing duties on authors: not found. **[re-check]** Per-author quota: "Authors are restricted in the number of submissions they can make per year" under a budget rule; "Authors who are reviewers or action editors enjoy doubled quotas"; desk-rejected submissions also spend budget. No authors may be added or removed after submission. [EP]
10. Deadlines: none; rolling submission. "TMLR is on its annual December break. Submissions will reopen on January 4, 2027." [Home]

---

## Common core (holds across the venues above, with the exceptions noted)

1. Use the venue's official style file unchanged. Changed margins, fonts, or spacing are a stated desk-rejection reason at NeurIPS, ICML, CVPR, ECCV, KDD, TMLR, ARR; AAAI forbids style changes (paper returned or page fee).
2. Where there is a main-text page limit it is hard (TMLR has none). Figures and tables count toward it; this is said in so many words at NeurIPS, CVPR, ECCV and ICCV 2025, and no page read exempts them. References do not count toward it, but AAAI caps them at 2 extra pages (9 total) and KDD's camera-ready caps references plus appendix at 3. Over length is a stated desk rejection at most venues (not stated on the pages read for AAAI or COLM).
3. Review is double-blind on every main research track: no names, affiliations, acknowledgments, or identifying links, in the paper and in the supplementary (grant IDs are named at CVPR, ECCV and ICCV 2025). Exceptions: KDD's Applied Data Science, Datasets & Benchmarks and AI for Sciences tracks are single-blind, and NeurIPS Evaluations & Datasets has a single-blind option.
4. arXiv preprints are allowed at every venue above (COLM and ECCV say so on their FAQ pages). Conditions vary: the submission must not point to the named version (ICML, AAAI, TMLR; NeurIPS, KDD and COLM say the preprint may go uncited); the preprint must not say it is under review there (NeurIPS, ICML, CVPR, ECCV, AAAI); ARR sets no restriction unless the author chose its binding no-preprint option.
5. Reviewers are not required to read appendices or supplementary material, so the main text must stand alone. Moving key content out to dodge the limit can itself be a desk rejection (ARR).
6. Authors are fully responsible for everything in the paper, including LLM output. An LLM cannot be an author (stated at NeurIPS, ICML, ARR, CVPR, AAAI, TMLR). Hidden prompt-injection text is banned by name at NeurIPS, ICML, ARR, CVPR, ECCV, AAAI; references that do not exist are named at NeurIPS, ARR, CVPR, ECCV, ICCV 2025, AAAI.
7. No dual submission to another archival venue. Non-archival workshops are stated to be fine at NeurIPS, ICML, ICLR, AAAI, KDD, COLM and TMLR; CVPR, ECCV and ICCV 2025 count a peer-reviewed workshop paper longer than four pages as a prior publication even without proceedings.
8. Conferences expect authors to review (TMLR: not found), and most require every author to have a complete OpenReview profile by the abstract or registration deadline (ICLR allows until the full-paper deadline; ARR allows non-submitting authors one week after the deadline). Deadlines are firm, usually with an abstract or registration deadline some days before the paper.

## Where venues differ most

- **Page limit and format:** 7 (AAAI), 8 (ICML, CVPR, ICCV, KDD, ARR long), 9 (NeurIPS, ICLR, COLM), 14 LNCS pages (ECCV), 4 (ARR short), any length (TMLR).
- **Where the appendix goes:** same PDF after references (NeurIPS, ICML, ICLR, ARR, KDD, COLM, TMLR; ICLR also accepts a separate file) versus a separate supplementary upload (CVPR, ECCV, AAAI). ECCV forbids appendices in the main PDF; AAAI counts in-paper appendices toward the limit.
- **Supplementary deadline:** same as the paper (NeurIPS, ICML, ICLR, ICCV 2025) versus later (AAAI +3 days, CVPR and ECCV +1 week).
- **Required extra sections:** NeurIPS checklist; ICML impact statement and AI disclosure; ICLR AI use statement; ARR Limitations and Responsible NLP Checklist; CVPR LLM Usage Statement; AAAI reproducibility checklist (separate upload); none found for ECCV, COLM or the KDD Research Track (KDD AI for Sciences requires a Limitations and Ethical Considerations section and a Generative AI Usage section).
- **LLM disclosure:** always, even for grammar (CVPR); substantive use, not routine editing (ICML, COLM, ARR; ICLR requires it for a listed set of uses and recommends it for the rest); only when part of the method (NeurIPS); a first-page footnote when an LLM helped write the paper (TMLR, per its FAQ); any AI system's role "properly documented in the manuscript" (AAAI, per its publications policy); no disclosure rule found (ECCV, ICCV 2025); not settled (KDD Research Track defers to ACM policy pages that did not open). At ICML, ICLR and CVPR the statement section itself must be in every submission, even when there is nothing to disclose.
- **Camera-ready extra page:** +1 at NeurIPS, ICML, ICLR, ACL/NAACL/EMNLP, KDD, ECCV (15 pages) and COLM; AAAI gives none free (up to two more pages at $300 each); not found for CVPR.
- **Per-author caps and reviewing duty:** 7 per cycle (KDD), 10 (AAAI main track), 20 (ICML, ICLR, ARR; ARR also 5 as first author), 25 (CVPR, COLM, ICCV 2025); a yearly budget (TMLR); not found (NeurIPS, ECCV). ARR ties review itself to supplying a reviewer, with a lottery otherwise.
- **Time zone:** AoE at NeurIPS, ICML, ICLR, CVPR, AAAI, KDD, COLM and the ACL venue calls; ECCV 2026 used 11:00 PM CET for submission; ICCV 2025 used 11:59 PM Hawaii time. ARR's own pages do not state one.
- **Promotion rules:** ARR has no anonymity period; NeurIPS, ICML, CVPR, ECCV and AAAI ban saying the paper is under review there (ECCV extends this to media and social media, and applies it from the day its guidelines were posted); NeurIPS also warns against aggressive advertising.
