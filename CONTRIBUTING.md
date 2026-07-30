# Contributing

Thank you for improving Awesome <topic>. Before opening a contribution, replace the template placeholders in this repository with the verified rules for the actual project.

## Before you contribute

1. Read `AGENTS.md` and the relevant project specifications.
2. Confirm that the proposed resource, correction, or documentation change is in scope for <topic>.
3. Provide verifiable source information and a concise explanation of reader value.
4. Do not submit invented data, unverified claims, copied content without permission, or placeholder material as finished work.

## Documentation and language

- Keep English pages in `docs/en/` and Chinese pages in `docs/zh/`.
- Preserve the required counterpart, keywords, links, and summary for every public bilingual page.
- Reuse identical text or images through relative symbolic links instead of duplicate files.
- Run `python3 tools/check_bilingual_files.py` after an authorized translation or bilingual documentation update.

## Review workflow

- Update the relevant specification before changing implementation or published content.
- Keep each commit focused, clear, and no longer than 10 lines of commit message text.
- Group remote pushes and pull requests into reviewable batches; do not create unnecessary remote activity.
- Open pull requests against `main`. A user performs the final merge in the web interface.
