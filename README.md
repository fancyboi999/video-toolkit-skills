# video-toolkit-skills

面向 Agent Skills 的视频工具集技能，用于下载视频/音频、提取字幕并清洗为文本，适配 yt-dlp 生态。

## 依赖
- yt-dlp
- ffmpeg
- python3

## Supported Agents
By default, install targets all agents. Use --agent <name> to install to a specific one.

| Agent | Flag | Install Location |
| --- | --- | --- |
| Claude Code | --agent claude | ~/.claude/skills/ |
| Cursor | --agent cursor | .cursor/skills/ |
| Codex | --agent codex | ~/.codex/skills/ |
| Amp | --agent amp | ~/.amp/skills/ |
| VS Code / Copilot | --agent vscode | .github/skills/ |
| Goose | --agent goose | ~/.config/goose/skills/ |
| OpenCode | --agent opencode | ~/.opencode/skill/ |
| Letta | --agent letta | ~/.letta/skills/ |
| Portable | --agent project | .skills/ (works with any agent) |

## 快速安装
示例（Claude Code）：

```bash
npx -y ai-agent-skills install fancyboi999/video-toolkit-skills --agent claude
```

安装到所有支持的 Agent（默认行为）：

```bash
npx -y ai-agent-skills install fancyboi999/video-toolkit-skills
```

便携安装（项目内目录，适配任意 Agent）：

```bash
npx -y ai-agent-skills install fancyboi999/video-toolkit-skills --agent project
```

## 快速使用
在 Agent 中直接描述意图即可（无需额外指令）：
- “下载这个视频”
- “提取字幕并转成文本”
- “只要音频”

## 目录结构
```
.
├── SKILL.md
├── scripts/
└── references/
```

## 仓库地址
https://github.com/fancyboi999/video-toolkit-skills
