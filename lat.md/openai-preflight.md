# OpenAI public package preflight

The public builder validates a portable Ask Lifesight package and the actual ZIP; production behavior, privacy policy content and portal scan results remain separate checks.

## Source validation

[[scripts/openai_preflight.py#check_source]] checks the production OAuth configuration, metadata, safe assets, review field shapes and parsed skill YAML before packaging.

Starting with version 0.3.3, the OpenAI package requires `extensions.com.openai.publication.countries`
to be `[]` for global availability. Omitting the field preserves the previous country restrictions.

## Archive validation

[[scripts/openai_preflight.py#check_zip]] refuses unsafe paths, normalization collisions, symlinks, unsupported private components and excessive archive sizes, then validates the extracted public payload.

The builder has explicit draft and submission-metadata modes. It adds no scheduled-task promise. A successful local check does not upload, submit, attest or publish anything.

## Regression coverage

The tests exercise malformed skill YAML, unsafe archives, credential-bearing URLs, invalid metadata, symlink leakage and incomplete final review materials.

Run `uv run --no-project --with jsonschema --with pyyaml --with pillow python -I tests/test_openai_preflight.py`. The current source and draft ZIP pass; final metadata mode remains blocked until a real accessible video URL is supplied. Dedicated reviewer execution and production MCP/skill scans require separate evidence.
