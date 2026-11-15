# skills

My personal agent skills, in the `nz-` namespace. Authored once here and symlinked into the global skills directories of Claude Code, Codex, Cursor, Kimi Code CLI, and ZCode.

- `skills/<name>/SKILL.md` — one directory per skill
- `scripts/sync-skills.sh` — validate and (re)link every skill into each agent's global skills directory

## Use

```bash
./scripts/sync-skills.sh --dry-run   # validate and preview
./scripts/sync-skills.sh             # create/repair links
./scripts/sync-skills.sh --prune     # also remove links for deleted skills
```

Add a skill by creating `skills/nz-<name>/SKILL.md` with `name` and `description` frontmatter, then re-run the script. Names must be lowercase kebab-case; the `nz-` prefix is required. A `/` is not valid in a skill name.

See [CLAUDE.md](CLAUDE.md) for the full workflow and the list of agent directories.

## 常用 Skill

日常在用的第三方 UI / 前端设计 skill。按 [CLAUDE.md](CLAUDE.md) 的约定，它们由 `npx skills`、agent 插件市场或各自的 CLI 安装到 `~/.agents/skills` / 插件目录，**不**放进本 repo；这里只记录来源和安装命令，方便换机器重建。

| Skill | 做什么 | 安装 |
| --- | --- | --- |
| [impeccable](https://github.com/pbakaus/impeccable) | 设计词汇表：`polish`、`bolder`、`critique`、`audit` 等 24 个命令，62 条规则检测 AI slop | `npx impeccable install`（在项目根目录运行，然后 `/impeccable init`） |
| [taste-skill](https://github.com/Leonxlnx/taste-skill) | anti-slop 前端：按 figma.com / x.ai 的水准生成公司站点，带真实浏览器检查 | `npx skills add https://github.com/Leonxlnx/taste-skill --skill "design-taste-frontend"` |
| [frontend-design](https://github.com/anthropics/skills/tree/main/skills/frontend-design) | Anthropic 官方示例：为 UI 找到独特的视觉方向、排版和布局 | `/plugin marketplace add anthropics/skills`，然后 `/plugin install example-skills@anthropic-agent-skills` |
| [ui-ux-pro-max](https://github.com/nextlevelbuilder/ui-ux-pro-max-skill) | 192 条 UI/UX 推理规则、80 种可搜索风格，含 brand / design-system / slides 等子 skill | `npm i -g ui-ux-pro-max-cli`，然后 `uipro init --ai universal --global` |
| [unslop](https://github.com/heydamir/unslop) | 把 vibecoded、AI 味重的 UI 改成有自身性格的设计界面 | `npx skills add heydamir/unslop`，或 `claude plugin install unslop --marketplace heydamir/unslop` |
