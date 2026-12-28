# Security Policy

Supported version: v0.1.0, the initial public release.

Known limits: documents are embedded locally only after the embedding model is downloaded on first run, with no local-files-only flag, pinned revision or cache documentation. Chunks carry no provenance, so results cannot be traced to a source file or page. There is no generation, citation or relevance threshold, and irrelevant queries still return nearest chunks, verified. Chunk parameters at or beyond the overlap limit hang the process, verified. Do not present output as a grounded answer.

Report vulnerabilities through the repository issue tracker without sensitive details, or contact the maintainer through his public profile.
