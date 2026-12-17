---
name: compile-data
description: turn lists of cabinet ministers into a table
---

## Compile Data

# Goal
review lists of cabinet ministers established by subagents and then create a table as output.

# Steps
1. review each list returned by subagents
2. where there is disagreement about who is in the cabinet/government, what position they hold, and whether they are members of the military, review the Wikipedia pages that the subagents used and, if necessary, read new Wikipedia pages to decide which agent is correct (or if none are correct).
3. create a list in the template prescribed under skills/filter-pages/template.md that is identical to the subagents where they agreed, and which contains the updates that you provided in step 2 in the case of disagreement.

# Output
Use the layout in table.md.
