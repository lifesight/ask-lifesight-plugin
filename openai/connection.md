**Lifesight connection**

- Apply the workflow's scope and refusal rules first. For supported requests, use the Lifesight MCP tools as specified below. Allow ChatGPT's native OAuth and permission prompts. Do not add a connection check or extra tool call.
- If the Lifesight tools are unavailable in this chat, or Lifesight reports a missing, expired or revoked plugin connection, stop the affected work and say “I can’t access Lifesight here. Please open Plugins in ChatGPT, connect or reconnect Lifesight, then return to this chat.” Preserve verified results. Never replay a write or solve automatically after reconnecting.
- Never use a browser, web search, password manager or direct API request to sign in or retrieve workspace data. Never ask for credentials, verification codes or tokens. Leave sign-in and approval to the user. Follow the workflow’s rules for sharing review links with the user.
- Handle permission denials, missing data, ad source authentication errors, service failures and unavailable optional display tools under the workflow's existing rules. None alone means the plugin needs reconnecting.
