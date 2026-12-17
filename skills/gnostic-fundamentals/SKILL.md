---
name: gnostic-fundamentals
description: Use this skill when the user asks what a gnostic concept means or how the theory works. Examples include what a gnostic weight is, what EGDF or ELDF means, what bounds of normality are, what the scale parameter does, why gnostic analysis differs from statistics, or what the second lens adds. It explains in plain language and links each idea to the library function. It runs no analysis.
---

# Gnostic fundamentals

Explain the theory simply, then connect it to the library call the user would make. Assume the user is curious and new to the theory, and may be learning to code at the same time. Do not run an analysis here. Route analysis requests to the audit or ML skills.

## How to explain

1. Start with an everyday picture in one or two sentences.
2. Give the plain definition. Use the terms in `references/concepts.md`.
3. Name the library object that computes it, so the user can connect the idea to code.
4. End with one question the user can ask about their own data.

## Core ideas, in order

1. **A reading is a record of an event.** Each measurement is the outcome of a physical process. Gnostic analysis asks what process produced a reading, and how far the reading lies from it.
2. **A weight is a share of influence.** The weights of all readings add to one. A reading that fits the process well gets a large share. A reading far from the pattern gets a small share. Nothing is deleted.
3. **No distribution is assumed.** The global and local distribution functions are learned from the readings, so no bell curve is imposed.
4. **Homogeneity asks whether the readings come from one process.** One peak in the density means one process. More peaks suggest mixed sources.
5. **Bounds come from the data.** The lower and upper bounds of normality are set by the readings themselves, not by a chosen significance level.
6. **The local scale parameter sets the resolution.** S_local has a practical range of 0.1 to 2. It controls how sharply the weights fall off, for ELDF, QLDF and the weights. A coarse scale gives a broad view, and a finer one shows more detail. The global scale S_global belongs to EGDF and QGDF, and is quoted only with them.

## Rules

- Say "gnostic weight" and "distribution function". Do not describe the library's outputs as probabilities. The theory does not treat them that way.
- Do not claim the gnostic approach is better than statistics. Describe where it adds a second view, and where statistics remains the main tool.
- A low weight is a reason to examine a reading, not to delete it.
- The explanation supports the user's own judgement. It does not replace the subject matter expert, whose job is to interpret the results.
- For terms and their library entry points, read `references/concepts.md`.
