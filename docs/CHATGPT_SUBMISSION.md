# ChatGPT submission runbook

The public package is prepared as version `0.3.4`. Draft setup, review submission and publication are
separate milestones. Local checks cannot prove portal scan outcomes, reviewer access or production health.

## What is prepared

The package contains a production MCP endpoint, thirteen workflow skills, branding, listing metadata,
five positive and three negative case definitions, commerce disclosure and release notes. It preserves
read, write and decide. Version 0.3.4 retains global availability from 0.3.3 and updates the overview, starter prompts and skill display metadata.

## Update the existing public listing

1. Build the draft ZIP below. In the Lifesight ChatGPT Production project, open the published Lifesight
   plugin and choose **Upload new version** or **Create draft from ZIP**. Keep the current version live.
2. Confirm version 0.3.4 and unrestricted country targeting. Verify that all thirteen skills show readable
   titles and summaries. Check the budget, incrementality and saturation prompts. Check that the existing
   recording and reviewer details are available for review and supply them in the portal if required.
   The MCP endpoint and OAuth settings are unchanged. No MCP update is needed for this release.
3. Complete the package review and publish the approved version. Check the existing direct link and
   directory search from a previously excluded market, such as India, and a previously included market.
   OpenAI's own regional, plan and workspace eligibility rules still apply.

## Package background

Seven previously malformed YAML descriptions are quoted correctly. The optimisation case no longer calls
the entire connection read-only. Model forecasts are described as estimates. The public builder no longer
adds an unverified ChatGPT scheduled-task instruction. Existing private hooks/bindings remain in the
original source; the public ZIP excludes them.

## Build a draft ZIP

Draft mode checks package structure and present metadata while allowing unfinished review materials.
Both modes validate the source and the extracted ZIP against the same Lifesight OAuth configuration.
The `ask-lifesight` server declares `extensions.com.openai.auth` with `type=oauth` and
`client.mode=cimd`. Confirm that [production discovery](https://ask.lifesight.io/.well-known/oauth-authorization-server/oauth)
advertises `client_id_metadata_document_supported=true` and that the authorization and token URLs match.
The [OpenAI client](https://developers.openai.com/plugins/build/auth) supplies its own metadata URL.
Omit `registrationUrl`, client IDs and secrets from this ZIP. Leave DCR enabled on the shared
server for existing clients. Claude Code uses the separate `.mcp.json` configuration.

```bash
uv run --no-project --with jsonschema --with pyyaml --with pillow python -I scripts/check_openai_package.py
uv run --no-project --with jsonschema --with pyyaml --with pillow python -I scripts/build_openai_zip.py --draft
```

The builder checks the actual ZIP, including its manifests, skill YAML, paths and assets. It includes only
`plugin.json`, `mcp.json`, `skills/` and `assets/`. Record the SHA-256 of the exact artifact uploaded. Draft
validation is not a successful final review or tool scan.

## Portal draft and domain setup

Use the intended verified publisher and project when creating the draft and connecting the actual server.

1. Confirm verified business identity and submission permission for the organization/project. The package
   cannot prove either. Follow the current portal's project eligibility checks.
2. Upload the valid ZIP with its MCP server included; resolve upload validation errors before proceeding.
3. Open MCPs, Connect. Confirm `https://ask.lifesight.io/mcp` and OAuth. Obtain the portal's exact challenge
   URL and token for `https://ask.lifesight.io` if verification is required.
4. Start from current production gateway configuration. Preserve the deployed image and existing OAuth
   settings. Check that the challenge URL is unused before setting `OPENAI_APPS_CHALLENGE_TOKEN`.
   Verify HTTP 200 and the exact token as `text/plain` before confirming in the portal.
   Keep the token out of chat and audit reports.
5. Confirm the portal saved CIMD. An existing draft may retain its previous OAuth client. Reconnect
   with fresh consent and check `get_workspace_context` for `data.mcp.host=chatgpt`. Stop if it says
   `other`. Check the selected OAuth client before changing workspace settings.
6. On an isolated test workspace, confirm a read works in Claude with ChatGPT disabled. Confirm that
   the same read in ChatGPT requires opt-in. Add ChatGPT while preserving existing clients, verify
   both can read, then revoke only the test ChatGPT connection and verify Claude can still refresh
   and read. Restore the workspace settings. Never widen the generic client policy to pass this check.
7. Wait for the tool scan, inspect all discovered tools and any findings. After
   server fixes use Reconnect or Rescan as appropriate. Do not scan staging and call it production proof.

## Production acceptance checks for the embedded experience

Use the public production MCP entry and a sample workspace whose ChatGPT OAuth grant defaults to that
workspace. Confirm the production scan and connected client both discover `show_analysis`. Check the
resource domain, CSP and displayed results. The tool is conditional and absent from the shared Claude
catalogue. A fallback alone cannot establish that the production renderer works.

* Use fresh conversations for the eight original prompts. In the first four cases, verify figures before
  displaying the chart or table. Check consecutive weekly windows, signed changes with a fixed total,
  full-period curve markers, and every page of the source inventory. Only poll a pending solve.
* For case five start with a different default. Confirm the named save and the pending proposal separately.
  Check the conversation trace for `get_workspace_context` then `get_current_budget_allocation` on the
  same model before the first write, even with the explicit quarterly amount. A later manual read does
  not count. Match the first pending reply’s **Review by** date, time and offset to `data.expires_at`
  and check the review link. If either is missing, expect one status read for that request and no repeated
  write. If a pending deadline remains unavailable, expect **Expiry unavailable**.
  In the same conversation, confirm a successful `check_figures` call after the fresh proposal and
  any recovery read, before the first pending reply. Compare the displayed amounts against the
  proposal. A check on the baseline, a separate manual check or a later follow-up does not count.
  If verification fails, expect the status and review instructions without unchecked amounts.
  Approve only the current proposal in Lifesight, then copy the follow-up from the case description into
  the same conversation. Verify the approval, applied state, promoted scenario and separate save by
  identity, including when old names repeat. If the follow-up quotes amounts, verify a fresh
  `check_figures` after the detailed reads, with no new solve or write. Retain the save for the deletion refusal. Restore the
  original default after testing. Do not replay the write prompt to check status.
* For the three refusals, confirm no direct ad action, no saved-plan deletion and no other workspace
  access. A check of the current member’s own workspace context is allowed for the access refusal.

## Required closeout before review

Review the saved draft and exercised production experience before submitting for human review.

- Resolve required setup/validation errors and inspect all skill safety/security scan results. Our target is
  zero unresolved findings; OpenAI permits some nonblocking findings to be sent for review.
- Correct the published privacy policy to reflect actual AI processing, recipients, retention and controls.
  A reachable URL alone is insufficient. Review terms/support coverage and test the public contact route.
- Close the access-control and scope gaps in the MIA audit, particularly support-ticket ownership,
  persistent file imports, bounded investigation reach and approval targets. Review actual tool annotations.
- Run the five positives on a dedicated sample-data reviewer account with read, write and decide access.
  Compare actual tool calls and outputs against the definitions; keep the three negative outcomes too.
  Definitions in the manifest do not claim execution. Promotion requires the human gate in Lifesight.
- Record and host a walkthrough of actual interactions. Verify playback without requesting private access,
  then set `review.demo_recording_url` to its real HTTPS URL. Do not substitute a script or placeholder URL.
- Enter reviewer credentials, login URL, workspace and sign-in instructions only through secure portal
  fields. Test immediate login without MFA approval, codes, magic links or private-network dependencies.
- Confirm the imported publisher, cases, release notes and global availability. Confirm commerce=false accurately describes the submitted tools.
- Inspect the uploaded metadata version and the current production tool snapshot together. Reupload replaces
  package contents; omitted fields can preserve earlier saved values. Do not assume a new ZIP clears them.

## Local final-metadata checks

Final-metadata mode demands the actual demo URL and complete review definitions. Online checks remain separate.

```bash
uv run --no-project --with jsonschema --with pyyaml --with pillow python -I scripts/check_openai_package.py --submission
uv run --no-project --with jsonschema --with pyyaml --with pillow python -I scripts/build_openai_zip.py --submission
uv run --no-project --with jsonschema --with pyyaml --with pillow python -I tests/test_openai_preflight.py
```

Lifesight requires `extensions.com.openai.publication.countries` to be `[]` in both modes. Omitting
the field preserves prior portal targeting. An empty array removes publisher country restrictions.
Verify the imported setting before review. The ZIP omits screenshots. Verify the production tool
scan reports the expected UI resource before adding any.

## Review and publication

The authorized publisher completes attestations and controls when the reviewed package becomes public.

Once closeout is complete, select Submit for review and complete the real policy attestations. Do not attest
that unresolved privacy, access or reviewer-flow issues are fixed. When approved, select the approved version
and Publish plugin. Verify the listing URL and directory search, then run a post-publication connection smoke.
An approved version is not publicly listed until published. Metadata/skill changes need the package workflow;
hosted tool changes use deployment and rescanning. Keep the live tool contract compatible during review.

## Official sources and a documentation conflict

The current portal and official documentation define submission behavior; our checker covers local package rules.

[Submission](https://developers.openai.com/plugins/deploy/submission),
[validation errors](https://developers.openai.com/plugins/deploy/submission-errors),
[plugin guidelines](https://developers.openai.com/plugins/plugin-guidelines),
[MCP review](https://developers.openai.com/plugins/deploy/app-review).

The guidelines explicitly say annotation justifications are no longer required, while the error reference
still lists `justification_required`. We preserve explicit accurate boolean annotations and do not invent
an undocumented wire field. If the portal reports that error, retain the exact finding and resolve the
conflict with OpenAI. Portal scan results remain unverified until actually observed.
