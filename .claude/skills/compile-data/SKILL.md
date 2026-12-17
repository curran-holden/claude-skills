---
name: compile-data
description: turn lists of cabinet ministers into a table
---

# Compile Data

## Goal
review lists of cabinet ministers established by subagents and then create a table as output.

## Steps
1. review each list returned by subagents
2. where there is disagreement about who is in the cabinet/government, what position they hold, and whether they are members of the military, read Wikipedia pages you determine to be relevant.
3. determine, based on step 2, the correct coding for the composition of the cabinet/government and whether a minister is a member of the military.
4. create a list in the template prescribed under skills/filter-pages/template.md that is identical to the subagents' lists where they agreed, and which contains the corrections that you provided in step 3 in the case of disagreement.

## Rules
1. if any determination cannot be made due to missing information put N/A.
2. when reading Wikipedia pages in the case of disagreement in step 2, you must re-read each source pages that a subagent used, but you are not restricted only to those pages

## Output
Use the layout in table.md.
