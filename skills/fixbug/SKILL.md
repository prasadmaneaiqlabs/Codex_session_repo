---
name: fixbug
description: Investigate and fix a reported software bug using a reproducible test-first workflow.
---

# TDD Bug Fix

Work on one reported bug at a time. Establish the expected and actual behavior, reproduce the issue, and trace the cause to specific code. If reproduction fails, report the evidence and uncertainty instead of assuming the report is valid. Use isolated test data when requests could change persistent or user-owned data.

Add a focused regression test that exercises observable behavior. Run it before the fix and confirm it fails for the reported reason; distinguish an environmental or test setup failure from a genuine reproduction. Use the project's existing test tools, or the standard library when appropriate.

If the user requires approval before implementation, present the evidence, impact, root cause, and proposed fix, then stop until approval. Respect any narrower permission for writing tests or changing data.

After authorization, make the smallest coherent fix. Run the regression test and relevant existing tests, then verify the affected behavior through the application when practical. For persistence bugs, read the data again after the write, preferably through the public interface, and verify unrelated records remain intact. Report what changed, test results, and any limits; do not claim a fix is verified if a check could not run.
