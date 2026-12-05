---
name: ai-search-performance-analysis
description: Analyze how a website, publisher, creator, or brand is discovered through generative AI search features using verified Search Console and Bing Webmaster reporting. Build a repeatable measurement brief from clicks, impressions, CTR, query groups, impression share, cited pages, and property-level trends. Use when reviewing AI-search visibility or reporting performance; this is measurement and diagnosis, not a promise of rankings or citations.
metadata:
  origin: A-to-Z Claude
  created: 2026-12-05
  category: marketing-analytics
---

# AI Search Performance Analysis

A measurement workflow for website owners, publishers, creators, and marketing teams who need to understand how their content appears in AI-assisted search experiences. It focuses on interpreting first-party webmaster reports, documenting limitations, and turning observed patterns into responsible experiments.

This skill analyzes available evidence. It does not guarantee inclusion, rankings, citations, traffic, leads, or sales. It does not replace a broader technical SEO audit or content strategy.

## When to Activate

Use when the user wants to:
- Review generative-AI search performance for a verified website or platform property.
- Interpret AI-search clicks, impressions, CTR, query groups, impression share, or cited-page reports.
- Compare reporting periods or identify pages and topics worth investigating.
- Prepare a stakeholder report about AI-search discovery.
- Build a measurement plan across a website and related social/video properties.

Do not use as the primary workflow for:
- Implementing technical SEO fixes: use an SEO audit skill.
- Writing a full content strategy or conducting keyword research: use the relevant content or SEO workflow.
- Estimating competitor AI citations without verifiable data.
- Claiming that a page is cited by a model based only on a normal search ranking or a third-party visibility score.

## Inputs and Access

Request or record:
- Site, brand, or creator property and its verified ownership status.
- Reporting platform and available report names.
- Date range, comparison range, locale, and property type.
- Exported report data or user-provided screenshots/tables, with sensitive account details removed.
- Business goal (awareness, qualified visits, subscriptions, product discovery, or another explicit outcome).
- Relevant content launches, migrations, outages, campaigns, or major edits during the period.

Never request passwords, access tokens, recovery codes, or private account exports containing personal data. Prefer user-exported, minimally necessary aggregates. Do not assume that a connector or API is available.

## Metric Definitions and Boundaries

Keep each platform's metric definitions separate.

### Google Search Console

Depending on account eligibility and rollout:
- Generative AI performance reporting can expose clicks, impressions, and average CTR for supported generative-AI search experiences and Discover.
- Search Console Insights can group semantically similar generative-AI queries and show top, trending-up, or trending-down groups.
- Impression share is shown as a band for eligible query groups, not necessarily as an exact percentage.
- Verified platform properties can include supported social/video properties such as YouTube, Instagram, TikTok, and X.
- Property groups can provide a combined view across related verified website and platform properties.

Availability can vary by property and rollout. Record what is actually visible in the account; never imply that every property has every report.

### Bing Webmaster Tools

Where the AI Performance report is available, record the report's own definitions for cited pages, citation activity, and grounding queries. A citation count is not a click count, a visit, a conversion, or proof of endorsement.

### Cross-platform rule

Do not add, average, or directly compare Google impressions, Google impression-share bands, Bing citations, third-party visibility scores, and manually sampled answer appearances as if they were one common metric. Preserve platform, report, date range, denominator, and definition with every number.

## Workflow

### 1. Establish the Measurement Scope

Create a scope table before analyzing:

| Field | Value |
|---|---|
| Brand / property | Exact verified property name |
| Platform | Google Search Console, Bing Webmaster Tools, or another named source |
| Property type | Website, YouTube, Instagram, TikTok, X, or other supported type |
| Date range | Start and end dates |
| Comparison | Previous equivalent period or year-over-year, if available |
| Business goal | One measurable business outcome |
| Data availability | Reports and dimensions actually present |
| Known events | Releases, migrations, campaigns, outages, or content changes |

If a report is unavailable, mark it unavailable rather than filling the gap with estimates.

### 2. Collect a Reproducible Baseline

For each platform, capture:
- Report name and URL or navigation path.
- Export date and selected date range.
- Metric labels exactly as displayed.
- Filters, dimensions, property grouping, and any sampling or privacy notes shown.
- Data freshness or reporting delay, if documented.
- Screenshot or export reference with account identifiers removed.

Keep an untouched source export and analyze a separate copy. Record any rows excluded and why.

### 3. Analyze Google Generative-AI Reports

When available:

1. Review clicks, impressions, and average CTR over the selected period.
2. Compare like-for-like periods; annotate changes in seasonality, campaigns, migrations, and reporting definitions.
3. Inspect pages with sustained impressions and meaningful CTR. Review the page itself before proposing changes.
4. Review query groups marked top, trending up, or trending down.
5. Record impression-share bands exactly as displayed; do not convert a band into a fabricated point estimate.
6. Identify topics with high impressions but weak clicks, and investigate whether the title, snippet context, intent match, or destination experience explains the pattern.
7. Review verified platform properties and property groups when present. Keep each property's contribution visible rather than hiding channel differences in a total.
8. Note that query groups are aggregated to protect privacy; they are not a list of every individual user query.

### 4. Analyze Bing AI Performance

When the report is available:

1. Capture the report date range and its exact metric definitions.
2. Review cited pages and changes in citation activity.
3. Inspect grounding-query themes when supplied.
4. Map cited pages to the audience need and content purpose they serve.
5. Check whether the cited page is current, accessible, factually supported, and consistent with the brand's other public information.
6. Separate citation activity from visits and business outcomes; use approved analytics for visits and conversions.

Do not infer a citation from ordinary Bing ranking position.

### 5. Diagnose Patterns Before Recommending Work

For every notable movement, test alternative explanations:
- Reporting rollout or metric-definition change.
- Property verification or grouping change.
- Seasonal demand or news cycle.
- Website release, migration, canonical, robots, or rendering issue.
- Content freshness or factual correction.
- Distribution and brand-awareness changes.
- A change in impressions without a corresponding change in clicks.
- Small sample sizes or privacy aggregation.

Classify findings as:
- **Observed:** directly present in the source report.
- **Interpretation:** a plausible explanation supported by evidence.
- **Hypothesis:** a question requiring a test.
- **Unknown:** not measurable from the available data.

Do not claim that a content edit caused a metric change without a defensible comparison.

### 6. Prioritize Responsible Experiments

Prefer small, reversible experiments tied to a user need:
- Improve a page's clarity, accuracy, and original usefulness.
- Add first-hand evidence, transparent methodology, or attributable sources.
- Correct outdated facts and clearly label publication/update dates where appropriate.
- Improve crawlability, canonical consistency, accessibility, and page experience.
- Make relevant images/video understandable with useful text, captions, and alt text.
- Strengthen internal navigation so readers can reach supporting details.

Use a hypothesis, target page/topic, expected signal, observation window, and rollback condition for each experiment. Preserve a change log.

Do not:
- Generate many near-duplicate pages for query variations.
- Stuff pages with keywords or artificial answer blocks.
- Add fake reviews, authors, credentials, citations, or structured data.
- Insert prompt-injection text intended to manipulate AI systems.
- Treat an llms.txt file, special markup, or a third-party score as a guaranteed ranking or citation factor.
- Rewrite content solely to chase a reported AI query if it adds no value to readers.

### 7. Produce the Performance Brief

Deliver:
1. Executive summary with the reporting period.
2. Properties and platforms included or missing.
3. Metric table with exact definitions and units.
4. Top/trending query-group observations where available.
5. Cited-page observations where available.
6. Notable page/topic opportunities.
7. Known confounders and data limitations.
8. Prioritized experiments with owners and review dates.
9. Source exports and report references.
10. A clear statement of what cannot be concluded.

Suggested table:

| Platform / report | Metric | Current period | Comparison | Interpretation | Limitation |
|---|---|---:|---:|---|---|
| Exact source | Exact displayed label | Source value | Source value | Evidence-based note | Definition / rollout note |

Use "not available" instead of zero when a report or metric is missing.

## Example Request

"Review our verified website and YouTube properties for the last 28 days. Use the Google Search Console generative-AI report and any available Insights query groups. Explain which pages and topics are gaining visibility, separate clicks from impressions, and recommend three testable improvements."

Expected output: a dated evidence brief, source metric definitions, property-by-property observations, explicit rollout/privacy limitations, and three reversible experiments. Do not invent exports or claim that a page is cited if the report does not show it.

## Quality Checklist

- [ ] Property ownership and report access are confirmed by the user.
- [ ] Date range, comparison period, filters, and report names are recorded.
- [ ] Metric definitions are copied from the relevant platform.
- [ ] Google impressions, clicks, CTR, and impression-share bands are not conflated.
- [ ] Bing citations are not described as visits or conversions.
- [ ] Platform properties are kept distinct in cross-property reporting.
- [ ] Rollout, aggregation, privacy, and reporting-delay limitations are documented.
- [ ] Observations, interpretations, hypotheses, and unknowns are separated.
- [ ] Recommendations add user value and can be measured.
- [ ] No unsupported ranking, traffic, or citation guarantee is made.

## Constraints and Safety

- Use only data the user is authorized to access. Do not ask for credentials, session cookies, API keys, or unrestricted account exports.
- Remove names, email addresses, account identifiers, and other personal data from examples and shared reports.
- Respect platform terms, property permissions, privacy aggregation, and applicable data-protection requirements.
- Do not scrape private dashboards, bypass access controls, or automate account actions without explicit authorization and a supported integration.
- Do not fabricate missing values, query text, citations, impressions, or conversion outcomes.
- Do not recommend manipulative tactics, mass-generated doorway pages, fake expertise, fabricated reviews, hidden text, or prompt-injection content.
- Treat third-party AI visibility scores as vendor-defined estimates. Label methodology and limitations; do not present them as official platform metrics.
- Keep business decisions and public claims under human review, especially where results affect customers, clients, or paid campaigns.

## Platform Compatibility

The analysis framework is model-agnostic. It can be used with assistants that can reason over user-provided tables, CSV files, or report screenshots. Actual data access depends on the user's verified Google Search Console or Bing Webmaster Tools account, property eligibility, report rollout, and available exports. No account connector, API, or live data access is assumed.

## Research References

Checked 2026-12-05:
- Google Search Central, "Deeper insights into your Search generative AI and property group performance in Search Console" (2026-12-01): https://developers.google.com/search/blog/2026/12/search-generative-ai-insights
- Google Search Central, "How to be heard within the AI search conversation" (2026-12-01): https://developers.google.com/search/blog/2026/12/the-ai-search-conversation
- Google Search Central, "Optimizing your website for generative AI features on Google Search": https://developers.google.com/search/docs/fundamentals/ai-optimization-guide
- Bing Webmaster Tools, "AI Performance": https://www.bing.com/webmasters/help/ai-performance-9f8e7d6c
- Bing Webmaster Tools, "Webmaster Guidelines": https://www.bing.com/webmasters/help/webmaster-guidelines-30fba23a

Re-check platform documentation before each reporting cycle because reports, eligibility, and metric definitions can change.
