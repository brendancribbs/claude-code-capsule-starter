---
description: Find a free Noland Context Capsule for a topic, download it, verify the SHA256 and answer with citations
argument-hint: <topic>
---
Use the `noland-context-capsules` MCP server for the topic: $ARGUMENTS

1. Call `search_capsules` with `free_only: true` and a short query. If nothing fits, say so and stop.
2. Call `preview_capsule` and read the license, `verified_at` and `valid_until`.
3. Call `download_free_sample`, fetch the zip from `sample_url`, and compare its SHA256 to `checksum_sha256`. Stop if they differ.
4. Answer from the rows only. Cite the capsule id, `verified_at` and the source URL for each fact.
5. If `valid_until` has passed, say the data may be stale. Never pay for anything.
