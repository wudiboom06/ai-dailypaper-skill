# 一分钟查 AI 日报转群文案

1. 电脑准备好 Python 3。复制下一句话给 Codex。

   > 请先审查 https://github.com/wudiboom06/ai-dailypaper-skill 中的 skills/ai-dailypaper，再安装这个 Skill，绝不修改 ~/.codex/config.toml。

2. 首次查询前，在个人主目录新建 `.ai-dailypaper` 文件夹。将星球文章里的只读 Token 单独一行保存为其中的纯文本文件 `token`（不带 .txt）。Mac 路径为 `~/.ai-dailypaper/token`，Windows 路径为 `%USERPROFILE%\.ai-dailypaper\token`。请只让本人读取，不要把 Token 发到聊天或上传到 GitHub。
3. 在新会话说「查今天的 AI 日报转群文案」或「查 20261208 的每日干货句子」。默认按北京时间查询。密钥轮换后用新值替换原文件。

脚本仅向固定 HTTPS 接口发送查询日期和只读密钥，无需安装 Python 第三方包，绝不修改 `config.toml`。
