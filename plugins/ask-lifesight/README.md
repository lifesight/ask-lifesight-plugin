# Lifesight Marketing Measurement & Budget Optimization

Compare platform-reported return on ad spend (ROAS) with incremental ROAS (iROAS) across Google Ads, Meta Ads, TikTok Ads and other channels available in your Lifesight workspace. See how much revenue your ads likely added, where returns start to fall and what a different budget could achieve.

## Get started

1. Add the plugin in Claude. Open its **Connectors** tab and reuse your existing [Lifesight connection](https://claude.com/marketplace/plugins/lifesight) or connect and authorize access.
2. Choose an eligible Lifesight workspace. You need an existing account and access to populated data. Your administrator must allow Claude.
3. Ask “Which marketing channels, models and dates can I analyze in this workspace?”

For Claude Code, use `/plugin marketplace add lifesight/ask-lifesight-plugin` followed by `/plugin install ask-lifesight@lifesight`. Follow the sign-in prompt when a tool first needs access.

## Try these 13 workflows

| Ask Claude | Workflow |
| --- | --- |
| Compare reported ROAS with incremental ROAS across Google Ads, Meta Ads and TikTok. Which channels drove additional revenue? | Attribution reconciliation |
| Which channels drove sales in the last two complete weeks? | Weekly performance |
| Why did ROAS drop last week? Check for spend anomalies and missing data. | Anomaly triage |
| How should we split next quarter’s budget to maximize modeled revenue? | Budget reallocation |
| What happens if we cut spend 10%, hold it flat or raise it 20%? | Scenario planning |
| Show where Google Ads hits diminishing returns and how much headroom remains. | Saturation and headroom |
| Which video or image tactics should we review for a refresh? | Creative performance |
| What did the last geo lift test show? Was the result significant? | Experiment readout |
| Which channel should we test next to reduce uncertainty? | Experiment roadmap |
| Is our marketing mix model reliable enough to plan with? | Model health |
| Did our Meta Ads data stop arriving even though the source is connected? | Data health |
| Prepare a one-page marketing effectiveness update for the board. | Board briefing |
| Explain the current saved plan’s costs and forecast to our CFO. | P&L translation |

## How to interpret an answer

Platform-reported ROAS measures revenue credited by an ad platform per dollar spent. Incremental ROAS estimates the additional revenue attributable to advertising per dollar spent. Marginal ROAS estimates the return on the next dollar. Compare figures with the same dates, currency and outcome. A lead count is a different outcome from revenue.

The connector reads Lifesight data through `https://ask.lifesight.io/mcp` using your existing permissions. It cannot connect new ad accounts directly. Reports depend on data coverage, models and experiments. Claude may show charts or tables and will flag missing evidence. A forecast is an estimate.

Optimization may create scratch scenarios. Ask explicitly to save a named plan. Changing the workspace default requires separate approval in Lifesight. The plugin cannot change ad platform spending or transfer money.

Each skill includes chart guidance that loads with the workflow. The plugin runs no startup command. If the data or client cannot support the requested chart, Claude can present a labeled table instead.

You can revoke access in Lifesight. See the [setup guide](https://docs.lifesight.io/docs/lifesight-connector-claude), [privacy policy](https://lifesight.io/privacy-policy) and [terms](https://lifesight.io/terms-of-service/).
