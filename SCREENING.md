# SCREENING — Fortune Cookie Wisdom for Developers

Authorization: "gas in semua misi yang mepet, lu bisa cek sendiri" (21 Nov 2026) and
"Kalo kena flag gas langsung aja jgn nunggu gw" (24 Nov 2026). Proceeding under those words.

Judge (tired senior engineer, criteria IN ORDER): 1. one original fortune-cookie
line for a developer, not a slogan/punchline/generic advice; 2. reads like a fortune
cookie: one short balanced sentence, single breath; 3. true about a dev day
(bugs, reviews, deploys, estimates, legacy code); 4. fresh turn, not a familiar
saying; 5. quiet twist / double meaning rewarding a second read. Pun only if it
carries the thought. Cap 120 chars, target 90-120.

Winner rules (26 Nov study): beat count >=2; last clause = punch/reframe; specifics
quota >=2 (digit / proper name / identifier); form fidelity (fortune-cookie voice:
prophetic, balanced, "you will / the X will"); human stakes; length budget used;
A/B reframe test (observation must end in a reframe, not a restatement).

## Candidates (char counts verified by python, see below)

1. "The bug you cannot reproduce in staging will introduce itself in production, on a Friday, to your on-call phone." (112)
   C1 pass, C2 pass, C3 strong (prod-only bug), C4 fresh-ish, C5 weak: last clause
   is a scene, not a reframe; specifics Friday only (no digit). REJECT: last clause
   describes, does not twist.
2. "Your estimate of 2 days will take 9, and the ninth day will teach you what the first eight were for." (100)
   C3 strong (estimates slip), C5 mild reframe, but "ninth day teaches you" is
   sentimental/wisdom-cliche, and the beat is arithmetic, not a scene. REJECT.
3. "The legacy code you curse was written by a tired engineer at 3 a.m., and your name is now on the next commit." (109)
   C1 pass, C2 balanced two clauses, C3 legacy code, C4 fresh (you become the
   cursed author), C5 double meaning: your name on the commit = you inherit the
   blame. Specifics: 3 a.m. (digit) only. STRONG, but wording is loose.
4. "Deploy on Friday and the weekend will review your code, line by line, in the language of pagers at 2 a.m." (105)
   C3 strong, C5 good (weekend as reviewer, pagers as language), but imperative
   opening reads as advice/slogan (C1 risk) rather than a fortune. REJECT.
5. "The reviewer who asks for one small change has already found the 47 lines you hoped nobody would read." (102)
   C3 strong (code review), specifics 47 + one small change, C5 twist: the change
   request means discovery. But single-beat observation, no second read. REJECT.
6. "You will fix the bug in 10 minutes and spend 3 hours explaining to the standup why it took all week." (100)
   C3 very true, specifics 10 / 3, beats 2. C5 weak: the twist is just "explaining
   takes longer", no double meaning. REJECT.
7. "The function you call 'temporary' has outlived 3 teams, 2 rewrites, and the engineer who named it." (98)
   Specifics 3 / 2, C3 legacy, C5 twist (the namer is gone). But C4 FAIL: "temporary
   code becomes permanent" is a familiar dev saying, restated. REJECT.
8. "Your code will pass every test on Monday and fail the one test that matters, in front of the customer, on Tuesday." (114)
   C3 true, specifics Monday/Tuesday, but last clause is a scene, not a reframe;
   "the one test that matters" is a familiar complaint. REJECT.
9. "The comment that says 'do not touch this' was written by someone who touched it, at 4 a.m., and never came back." (112)
   C3 legacy, C5 good twist (the warner broke the rule and vanished), human stakes.
   Specifics: 4 a.m. only; "never came back" is slightly dark/absurd for a fortune
   cookie (C2 voice risk). RUNNER-UP.
10. "A quiet deploy on Friday at 5 p.m. will teach you more about your system than a year of calm Mondays." (101)
    C3 deploy truth, specifics Friday 5 p.m. / year, but reads as generic advice
    (C1 risk) and the twist is just a comparison. REJECT.
11. "The bug is not in the code you wrote today; it is in the line you copied in 2019 and never read again." (102)
    C3 true, specifics 2019, C5 mild. But "not X; it is Y" is a binary-contrast
    construction (stop-slop) and the fortune voice is weak. REJECT.
12. "You will ship the feature on time, and the user will ask for the button you deleted in the second review." (105)
    C3 true, but last clause is a scene with no reframe, and "ship on time" is
    generic. REJECT.

## Winner

Candidate 3, tightened in revision (v2): "The legacy code you curse was written
at 3 a.m. on a Friday, and your name goes on the next commit."

Why it wins the screening: fortune-cookie voice (balanced two-clause prophecy,
single breath); true legacy-code observation; fresh turn (the cursed author was
just a tired engineer like you, and now the curse passes to you); quiet double
meaning in "your name goes on the next commit" (literal edit + inheriting the
blame / becoming the next cursed author); specifics quota met (3 a.m. digit +
Friday); human stakes (you, the tired engineer, the next commit); length in
target band. The v2 edit cuts "by a tired engineer" / "is now" slack, adds
Friday as a second specific, and makes the final clause ("your name goes on the
next commit") the reframe: the last clause alone reframes the whole line.

## Top 3 summary

1. WINNER (v2 of #3): "The legacy code you curse was written at 3 a.m. on a Friday, and your name goes on the next commit."
2. Runner-up (#9): "The comment that says 'do not touch this' was written by someone who touched it, at 4 a.m., and never came back."
3. Third (#6): "You will fix the bug in 10 minutes and spend 3 hours explaining to the standup why it took all week."
