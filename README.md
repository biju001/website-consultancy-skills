# Website Consultancy Skills

A lightweight, MIT-licensed toolkit for website consultancy, client discovery, competitor analysis, SEO and UX reviews. Turn a partial brief into an agreed review scope and reusable AI prompts for ChatGPT, Gemini, Claude or Codex.

## Quick start

1. Fill in the [client intake](guides/INTAKE.md) and collect only the documents you are authorised to use.
2. Follow the [document-first workflow](guides/WORKFLOW.md) to extract requirements, resolve important unknowns and select relevant modules.
3. Use the [prompt guide](guides/PROMPTS.md) to create one task prompt for your chosen platform. Record evidence and uncertainty before recommending changes.

## Install

Download your ZIP from the [v1.0.0 release](https://github.com/biju001/website-consultancy-skills/releases/tag/v1.0.0). Each archive contains setup instructions and self-contained Markdown guides. There are no scripts, external skill dependencies or API keys required to use the packages.

| Platform | Setup |
|---|---|
| ChatGPT | Extract the ZIP. Paste the project instructions into Project settings and add the guides as sources, or paste relevant sections into chat. |
| Gemini | Upload the Skill ZIP where supported, or extract and paste the guides. For Deep Research, use a separate chat with an approved prompt and references. |
| Claude | Upload the Skill ZIP if custom skills and code execution are available. Otherwise paste the guides or add them to Project Knowledge. |
| Codex | Extract the top-level skill folder into your project's `.agents/skills/`. Start a new turn and invoke `$community-website-consultancy`. |

Archive structures were checked offline. Signed-in uploads, native activation in the target apps and model-specific behaviour were not tested. The Markdown route works as a copy-and-paste fallback. [ChatGPT Projects](https://help.openai.com/en/articles/10169521-projects-in-chatgpt) · [Gemini Skills](https://support.google.com/gemini/answer/17094296) · [Claude Skills](https://support.claude.com/en/articles/12512180-use-skills-in-claude)

## Practical use cases

- Review booking friction on a small service website without expanding into a full SEO audit.
- Compare direct competitors with dated evidence and keep design inspiration in a separate list.
- Turn meeting notes and an existing brief into a first-pass navigation plan without repeating answered questions.

Try the [fictional examples](examples/SCENARIOS.md). For contributions, open an issue or pull request with a fictional or public example and steps to verify the change. Test ZIP updates with `python3 tools/build_packages.py` and `python3 tools/verify.py`. Keep client documents and credentials out of submissions.

## Author and licence

Created by **Iqram Ahmed**, author of the original toolkit orchestration and the Community Edition. [Portfolio](https://iqramahmed.com/) · [LinkedIn](https://www.linkedin.com/in/iqramahmed/)

The [MIT License](LICENSE) covers Iqram Ahmed's original Community Edition contributions. Personal and commercial use, modification and redistribution are permitted under its terms. Optional upstream skills retain their respective authorship and licences. [Third-party notices](THIRD_PARTY_NOTICES.md)
