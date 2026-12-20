# User evaluation plan (A16 extension, RQ4)

This plan adds a small evaluation **with participants** to the researcher-led evaluation in [evaluation.md](evaluation.md). It answers **RQ4**: *how effectively can a reproducible Power BI artefact communicate these relationships and their limitations to an informed non-specialist?* It contributes to **Obj6**.

**Why add participants:** the researcher-led evaluation has a known limitation. The researcher built the dashboard, so problems a first-time user would meet may be missed. Three participants test whether real users hit the same issues as the walkthrough, or different ones. A few users find most of the serious problems (Nielsen and Landauer, 1993), so three is enough for a formative check; it is not a statistical sample.

## 1. Approval

| Item | Status |
|---|---|
| Supervisor approval | Obtained (8 December 2026) |
| University ethics | No further form needed (confirmed by the supervisor): covered by the ethics form the supervisor signed at the start of the project |
| Change to the requirements | Done (20 December 2026): R16 in [requirements.md](requirements.md) now includes this evaluation as part (b), a "Should" |

Participants are still given the information sheet and sign the consent form (section 6) before taking part.

## 2. Participants

- **Number:** 3.
- **Who:** informed non-specialists. Adults (18+) who are comfortable reading charts but have **not** studied statistics or econometrics, and who are not water-industry analysts. For example: classmates from non-statistics courses, friends or family, or local-council or community contacts.
- **Not eligible:** anyone who has seen the dashboard before or helped build it, and anyone under 18.
- **Recruitment:** a personal invitation (message or in person) using the information sheet in section 6. Taking part is voluntary and unpaid.

## 3. Procedure (about 30 minutes per participant)

| Step | Time | What happens |
|---|---|---|
| 1. Welcome | 3 min | Give the information sheet; answer questions; sign the consent form |
| 2. Introduction | 2 min | Read the script (section 4); open the dashboard on the Home page in Power BI Desktop |
| 3. Practice | 2 min | Show the think-aloud method on one practice question that is not a task: *"What years does the dashboard cover?"* |
| 4. Tasks | 15 min | The participant does tasks P1–P6 (and optionally P7), thinking aloud. The researcher fills in the observation sheet and does not help, unless the participant is stuck for 3 minutes |
| 5. Questionnaire | 5 min | The System Usability Scale (SUS) and two open questions |
| 6. Close | 3 min | Thank the participant; answer questions |

**Setting:** the researcher's laptop, Power BI Desktop, full screen, opened on Home with the picker on "Base spending per property". The file is reset before each participant.

**Reset before each session:** close Power BI without saving changes, then reopen `dashboard/wastewater_dashboard.pbix`.

## 4. Script (read aloud)

> Thank you for helping. I'm testing a dashboard, not you, so there are no wrong answers. If something is hard to find, that tells me what to improve.
>
> Please think aloud as you go: say what you're looking for, what you expect to happen, and anything that confuses you. I won't help during the tasks, because I want to see how the dashboard works on its own. If you get stuck, just say so and we'll move on.
>
> In this version of Power BI, to use the page buttons at the top you hold **Ctrl** and click. You can also use the page tabs at the bottom.

## 5. Tasks (participant sheet)

Give one task at a time, printed on a card. Answers are on the researcher's copy only.

| # | Task (participant wording) | Researcher's answer | Matches |
|---|---|---|---|
| P1 | Is the amount companies spend on running their sewers linked with sewer flooding, sewer collapses or pollution incidents? | No clear association for any outcome | T1 |
| P2 | Did pollution incidents at Thames Water go up or down between 2017-18 and 2024-25? | Up, from 27.80 to 43.13 per 10,000 km of sewer | T2 |
| P3 | For sewer collapses, how big is the estimated link with spending, how uncertain is it, and is there a clear link? | −0.22, range −1.57 to 1.14; no | T3 |
| P4 | The researcher tested the answer in different ways. Did any of the tests come close to showing a link? | Pollution with spending one year earlier (−2.12), but its range crosses zero | T4 |
| P5 | Where do the sewer collapse figures come from, and what are they measured in? | Ofwat Historical performance trends file; collapses per 1,000 km of sewer | T5 |
| P6 | Based on this dashboard, would it be fair to say that spending more causes fewer floods? Why? | No: associations, not causes; and no clear association | T6 |
| P7 (optional) | Without the mouse, go to the "RQ3 Checks" page. | Keyboard navigation | T7 |

## 6. Participant information sheet and consent form

**Information sheet**

> **Project:** Wastewater base spending and operational outcomes (MSc Data Science dissertation, UWE Bristol).
>
> **What is this about?** I have built a dashboard that shows whether water companies' spending on their sewers is linked with flooding, collapses and pollution. I want to find out whether people can understand it.
>
> **What will I do?** Use the dashboard for about 30 minutes, answer six short questions using it while thinking aloud, then fill in a 10-question form.
>
> **Is it about me?** No. It tests the dashboard, not you. There are no right or wrong answers.
>
> **What will be recorded?** Only written notes: which tasks were completed, how long they took, and what you said about the dashboard. No audio, video, screen recording or photos. Your name is not written on any notes; you are recorded as P1, P2 or P3.
>
> **Do I have to take part?** No. You can stop at any time without giving a reason. You can withdraw your answers until date: 7 January 2027, after which they are combined into the results.
>
> **How is the data kept?** Anonymous notes are stored on the researcher's password-protected university OneDrive and deleted after the dissertation is marked. Consent forms are kept separately from the notes.
>
> **Contact:** the researcher's university email, and the supervisor's name and email, are given on the printed sheet.

**Consent form** (tick each box)

- [ ] I have read the information sheet and had the chance to ask questions.
- [ ] I understand that taking part is voluntary, and that I can stop at any time.
- [ ] I understand that I can withdraw my answers until the date given on the information sheet.
- [ ] I understand that only anonymous written notes will be kept, with no recordings.
- [ ] I agree that anonymous findings and quotes may be used in the dissertation.
- [ ] I am 18 or over.

Name: ____________  Signature: ____________  Date: ____________

## 7. Observation sheet (one per participant)

Participant: P__  Date: ______  Start time: ______

| Task | Completed (Yes / With difficulty / No) | Time (min:sec) | Pages visited | Hesitations or wrong turns | What they said (short quotes) | Help given? |
|---|---|---|---|---|---|---|
| P1 | | | | | | |
| P2 | | | | | | |
| P3 | | | | | | |
| P4 | | | | | | |
| P5 | | | | | | |
| P6 | | | | | | |
| P7 | | | | | | |

**Answer quality:** for P3, P4 and P6, also record whether the participant mentioned the **uncertainty** (the range or zero line) and avoided **causal** wording. These link directly to R14.

## 8. Questionnaire

**System Usability Scale (Brooke, 1996).** Each statement is rated 1 (strongly disagree) to 5 (strongly agree).

1. I think that I would like to use this system frequently.
2. I found the system unnecessarily complex.
3. I thought the system was easy to use.
4. I think that I would need the support of a technical person to be able to use this system.
5. I found the various functions in this system were well integrated.
6. I thought there was too much inconsistency in this system.
7. I would imagine that most people would learn to use this system very quickly.
8. I found the system very cumbersome to use.
9. I felt very confident using the system.
10. I needed to learn a lot of things before I could get going with this system.

**Scoring:** for odd items, score = rating − 1; for even items, score = 5 − rating. Add the ten scores and multiply by 2.5, giving 0–100. A score of about 68 is average (Sauro, 2011). With three participants, report each score and the range; no average is claimed as representative.

**Open questions**
1. What was the most useful part of the dashboard?
2. What was the most confusing part, and what would you change?

## 9. Analysis

1. **Task results:** a table of completion and time for each task and participant.
2. **Issues:** each problem seen is described, rated on Nielsen's 0–4 severity scale (see [evaluation.md](evaluation.md)), and matched to the walkthrough issues I1–I7 or recorded as new.
3. **Comparison:** which walkthrough issues participants also hit, which they did not, and which new issues appeared. This tests the self-evaluation bias noted in the evaluation.
4. **Fixes (D3):** issues rated 2 or above are fixed and re-checked, as in the researcher-led evaluation.
5. **SUS:** each participant's score.

Results are added to [evaluation.md](evaluation.md) as Part 4.

## References

Brooke, J. (1996) SUS: a "quick and dirty" usability scale. In: Jordan, P.W., Thomas, B., Weerdmeester, B.A. and McClelland, I.L. (eds.) *Usability evaluation in industry*. London: Taylor & Francis, pp. 189–194.

Nielsen, J. and Landauer, T.K. (1993) A mathematical model of the finding of usability problems. In: *Proceedings of the INTERACT '93 and CHI '93 Conference on Human Factors in Computing Systems*. New York: ACM, pp. 206–213.

Sauro, J. (2011) *A practical guide to the System Usability Scale: background, benchmarks and best practices*. Denver: Measuring Usability LLC.
