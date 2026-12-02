# Local state and web handoff
The installed schema lives in src/co_writer/schema.json. Application version 3 retains schema version 2. The seven editorial steps fit the existing four production stages: planning, writing, visual development and compilation.
Research and deslop propose changes. Plan owns the approved bible, voice locks and private chronology. Write accepts versioned beats and publishes explicit disclosures. Both visual roles attach visual records to an accepted beat. Compilation reads a snapshot.
Use memory.update(project, expected_revision, callback, route=...) for writes. An obsolete revision or out-of-scope key raises an error. Reload before retrying. Keep a source beat ID and version for every board.
Place secrets in author_truth in event order; place separate observable wording in reader_known at a specific accepted beat/version. Use reader_view with an explicit cutoff and an outline in reading order.
Web checkpoint fields: project, language, revision, accepted beat, proposed beat, viewpoint, address locks, public clues, pending editorial decision. Copy the checkpoint into the next session. Never tell an author that a chat-only change was saved on disk.
