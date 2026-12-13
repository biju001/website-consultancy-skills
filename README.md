# Website Consultancy Skills for Digital Product Discovery

[View the canonical skill on GitHub](https://github.com/biju001/website-consultancy-skills/blob/main/skills/community-website-consultancy/SKILL.md)

An MIT-licensed Agent Skill for consultants, product designers and small teams. Read a client brief, diagnose the underlying problem and scope a focused review for websites, mobile and web apps, SaaS, commerce, marketplaces, enterprise and internal systems, or hybrid products. Generate a task prompt and a lightweight deliverable with a manual handoff.

## Quick start

1. Fill in the [client intake](skills/community-website-consultancy/INTAKE.md) and collect only the documents you are authorised to use.
2. Follow the [document-first workflow](skills/community-website-consultancy/WORKFLOW.md) to extract requirements, resolve important unknowns and select relevant modules.
3. Use the [prompt guide](skills/community-website-consultancy/PROMPTS.md) to reuse your consultant profile, choose one suitable platform, draft one approved task prompt and prepare a six-field handoff. Record evidence and uncertainty before recommending changes.

## Install

Install the [standalone Agent Skill](skills/community-website-consultancy/SKILL.md) into a compatible local agent:

```sh
npx skills add biju001/website-consultancy-skills
```

The command targets the GitHub repository. The v1.1.0 skill layout was tested against a local mirror before publication. For the current published version, use the ZIPs from the [releases page](https://github.com/biju001/website-consultancy-skills/releases). Each archive contains setup instructions and self-contained Markdown guides. There are no scripts, external skill dependencies or API keys required to use the packages.

| Platform | Setup |
|---|---|
| ChatGPT | Extract the ZIP. Paste the project instructions into Project settings and add the guides as sources, or paste relevant sections into chat. |
| Gemini | Upload the Skill ZIP where supported, or extract and paste the guides. For Deep Research, use a separate chat with an approved prompt and references. |
| Claude | Upload the Skill ZIP if custom skills and code execution are available. Otherwise paste the guides or add them to Project Knowledge. |
| Codex | Extract the top-level skill folder into your project's `.agents/skills/`. Start a new turn and invoke `$community-website-consultancy`. |

Archive structures passed offline verification, and the extracted Codex package was used in a signed-in fictional assessment. The web smoke tests below are owner-reported. They do not establish support for every plan or native route. The Markdown route works as a copy-and-paste fallback. [ChatGPT Projects](https://help.openai.com/en/articles/10169521-projects-in-chatgpt) · [Gemini Skills](https://support.google.com/gemini/answer/17094296) · [Claude Skills](https://support.claude.com/en/articles/12512180-use-skills-in-claude)

## Candidate compatibility

| Route | Smoke test |
|---|---|
| ChatGPT | Owner-reported PASS for mobile app UX. |
| Gemini Web | Owner-reported PASS for checkout assessment, with a minor exclusion-wording issue. Confirm the exclusions before starting. If the interface requires individual uploads, paste the body of SKILL.md and upload INTAKE.md, WORKFLOW.md and PROMPTS.md. |
| Codex | Independently verified from the extracted package. |
| Claude native | Deferred. Use the Markdown fallback. |
| Other native routes | Prior distribution evidence is documented. Current activation is unverified. |

## Practical use cases

- Review booking friction on a small service website without expanding into a full SEO audit.
- Compare direct competitors with dated evidence and keep design inspiration in a separate list.
- Review failed onboarding states in a mobile app using the existing brief and a small approved sample.
- Map a staff or marketplace handoff with the relevant roles, exception and recovery checks.

Try the [fictional examples](examples/SCENARIOS.md). For contributions, open an issue or pull request with a fictional or public example and steps to verify the change. Test ZIP updates with `python3 tools/build_packages.py` and `python3 tools/verify.py`. Keep client documents and credentials out of submissions.

### Gemini CLI extension — legacy users only

Google ended Gemini CLI service for individual Free, Pro and Ultra accounts on 18 June 2026. Use the Antigravity route for current individual Google agent access. Use the following command only if your account still has eligible legacy access. [Google migration notice](https://developers.googleblog.com/an-important-update-transitioning-gemini-cli-to-antigravity-cli/)

```sh
gemini extensions install https://github.com/biju001/website-consultancy-skills --ref=main
```

Review the install prompt, then restart Gemini CLI. Use `/skills list` to check for `community-website-consultancy` and ask Gemini to use it on an approved brief. The extension uses the existing skill and Markdown guides, with no MCP server or extension-specific credentials. It is free under MIT. The retained manifest preserves the legacy route. Current activation on a legacy account is unverified. The `main` ref installs from the repository; the existing `gemini.zip` is for Gemini Web. [Gemini CLI extension guide](https://geminicli.com/docs/extensions/reference/)

### Google Antigravity plugin

Install directly from this GitHub repository using the Antigravity CLI:

```sh
agy plugin install https://github.com/biju001/website-consultancy-skills
agy plugin list
```

Look for `website-consultancy-skills`, then invoke `/community-website-consultancy` in Antigravity with an approved brief. The plugin reuses the canonical Markdown skill and does not add MCP servers or hooks. [Official Antigravity plugin guide](https://antigravity.google/docs/plugins/)

## Frequently asked questions

**Does it run a full site audit?** It helps scope a basic search or usability review and capture evidence. It does not crawl sites automatically, provide ranking data or replace a specialist audit.

**Do I need paid tools?** The Markdown workflow needs no API keys or separate service. Platform subscriptions and upload features depend on your account.

**How should I handle a client brief?** Read authorised material first, share only approved excerpts, and use a fictional example when testing.

See the [distribution register](docs/DISTRIBUTION.md) for Claude Code, Gemini CLI, Cursor and other Agent Skills-compatible installation routes.

## Author and licence

Created by **Iqram Ahmed**, Product Designer & Digital Transformation Consultant and author of the original toolkit orchestration and the Community Edition. [Portfolio](https://iqramahmed.com/) · [LinkedIn](https://www.linkedin.com/in/iqramahmed/)

The [MIT License](LICENSE) covers Iqram Ahmed's original Community Edition contributions. Personal and commercial use, modification and redistribution are permitted under its terms. Optional upstream skills retain their respective authorship and licences. [Third-party notices](THIRD_PARTY_NOTICES.md)


## Maintainer

Maintained by Iqram Ahmed — Senior Product Designer
& SaaS Consultant.

- [Professional Portfolio](https://iqramahmed.com/)
- [LinkedIn](https://www.linkedin.com/in/iqramahmed/)
- [Digital Resources](https://iqramahmed.gumroad.com/)
