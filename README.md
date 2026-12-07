# /architect-ai

An AI copilot for **solution architects** and **enterprise architects**. It doesn't hand you a list of tools. It works the way a trusted advisor does: business outcome first, then options, trade-offs, a recommendation, the residual risks, and how to measure success.

Use it in Claude Code (desktop app, VS Code or terminal), Claude Desktop, claude.ai, Codex, Cursor, GitHub Copilot and the other [Agent Skills](https://agentskills.io) hosts. It is plain instructions: there is nothing to run, no API key, and no dependency.

> The skill answers in **your** language.

## What it does

Before suggesting any technology, it pins down five things: the **business outcome**, the **users and stakeholders**, the **data**, the **constraints** and the **success metrics**. If one is missing, it asks instead of guessing.

| Solution architect | Enterprise architect |
|---|---|
| One-page use-case framing + open questions for the business | Decision-point map: where intelligence should live in your processes |
| Rule, workflow or agent? (deterministic first) | 5-layer read of the agentic enterprise: engagement, insight, agency, work, context |
| Keep / extend / buy / build comparison (keeping your current stack is the baseline to beat) | Portfolio (value × feasibility) and roadmap: Plan → Govern → Secure → Build → Operate |
| Agentic reference architecture: event → context → harness + pluggable model → governed action → feedback | Governance: AI CoE, RACI, control mapping, agent registry |
| Multi-agent orchestration (sequential, concurrent, handoff, group chat, magentic), MCP and A2A | AI business case: ROI, full TCO including decommissioning |
| AI-specific NFRs, security and responsible-AI review, evaluation plan (gold/red datasets) | One-page executive summary |

Every recommendation is measured on **three levels**: system (latency, failures, cost), decision quality (grounded, right tool, policy respected, overridden?) and business outcome (retention, revenue, SLA, risk).

Outputs: ADRs, framing sheets, NFR tables, C4 or Mermaid diagrams, ArchiMate element lists, RACI, ROI/TCO models. Unsourced figures are always flagged **to validate**.

## Choose your app

| Where you use your agent | Start here |
|---|---|
| **Claude Desktop (Code)** | [Install through Customize](#claude-desktop) |
| **Claude Code in VS Code** | [Use the plugin window](#claude-code-in-vs-code) |
| **Claude Code in a terminal** | [Plugin commands](#claude-code-in-a-terminal) |
| **claude.ai (web, Chat, Projects)** | [Upload the skill](#claudeai) |
| **Codex (desktop, CLI, IDE)** | [Ask Codex to install it](#codex) |
| **Cursor, Copilot, or another agent** | [Skills CLI](#other-agents) |

Pick **one** installation method per agent.

### Claude Desktop

1. Open **Claude Desktop** and click **Customize** in the sidebar.
2. Select **Plugins**, open **Add**, then choose **Add marketplace** → **Add from a repository**.
3. Paste this URL and click **Sync**:

```text
https://github.com/devzhr/architect-ai
```

4. Find **architect-ai** in the marketplace and install it. Adding the marketplace alone does not install it.
5. Start a **Code** session and [try it](#try-it).

### Claude Code in VS Code

1. Open the **Claude Code** panel and type **`/plugins`**.
2. Under **Marketplaces**, add `devzhr/architect-ai`.
3. Back in **Plugins**, find **architect-ai** and choose **Install for you**.
4. Type `/architect-ai` and pick the suggested skill.

### Claude Code in a terminal

Inside a Claude Code session:

```text
/plugin marketplace add devzhr/architect-ai
/plugin install architect-ai@architect-ai
```

<details>
<summary>From an ordinary shell prompt instead</summary>

```bash
claude plugin marketplace add devzhr/architect-ai
claude plugin install architect-ai@architect-ai
```

Then start a new Claude Code session.

</details>

### claude.ai

Because the skill is instructions only, it also works in Chat and Projects.

1. Download `architect-ai.skill` from the [latest release](https://github.com/devzhr/architect-ai/releases/latest). Or build it yourself with `./build-skill.sh`.
2. In claude.ai, open **Settings → Capabilities → Skills**, click **Upload skill**, and select the file.
3. Turn the skill on, then ask for something architectural.

### Codex

Paste this into Codex's message box:

```text
Use $skill-installer to install the architect-ai skill from:
https://github.com/devzhr/architect-ai/tree/main/skills/architect-ai
```

<details>
<summary>Alternative: native Codex plugin</summary>

```bash
codex plugin marketplace add devzhr/architect-ai
codex plugin add architect-ai@architect-ai
```

</details>

### Other agents

With [Node.js](https://nodejs.org/en/download) installed:

```bash
npx skills add devzhr/architect-ai -g --skill architect-ai
```

Select your agent when prompted, then restart it. See the [Skills CLI docs](https://github.com/vercel-labs/skills).

## Try it

```text
/architect-ai frame this use case: an AI assistant for 2,000 customer service agents
```

```text
/architect-ai write an ADR: managed AI platform vs custom RAG for internal knowledge
```

```text
/architect-ai where should AI live in our order-to-cash process, and how do we measure it?
```

```text
/architect-ai build the business case and TCO for an invoice-matching agent
```

Expect clarifying questions first. That is the point.

## A week with the copilot

| When | Activity | What the AI does |
|---|---|---|
| Monday | Use-case framing | Workshop notes → framing sheet + 3 open questions |
| Tuesday | Options & ADR | Three options (including "no AI"), trade-off table, ADR ready to review |
| Wednesday | Diagrams | C4, Mermaid or ArchiMate list from a text description |
| Thursday | Architecture review | AI NFR checklist, threat model (prompt injection, least privilege) |
| Friday | Business case | Full TCO, ROI, assumptions flagged to validate |

## Guardrails built in

- Least privilege: agents get the same permissions as the humans they act for.
- Human-in-the-loop on irreversible actions.
- Prompt injection and data residency are always covered in reviews.
- It never claims to know a technology it doesn't. It says so and proposes how to evaluate it.
- It reminds you of your organization's AI usage policy before handling client data.

## Development

```bash
python3 -m pytest -q      # manifests, versions, frontmatter
./build-skill.sh          # dist/architect-ai.skill
```

Release by tagging `vX.Y.Z`. CI attaches the `.skill` bundle to the GitHub release.

## License

[MIT](LICENSE)
