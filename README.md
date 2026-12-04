# 📰 RSS 每日摘要 - GitHub Actions 版（当前已手动停用）

> **运行状态**：本仓库的定时工作流（`.github/workflows/rss-digest.yml`）当前处于 **`disabled_manually`** 停用状态。AI 资讯日报已迁移至独立仓库 [SuperAvenger/ai-news-daily](https://github.com/SuperAvenger/ai-news-daily)，**请勿直接重新启用本工作流**，以免与 AI 资讯日报在 07:00 产生重复推送。

## 原有功能与配置说明

- 原定时计划：`.github/workflows/rss-digest.yml` 配置 `cron: '0 23 * * *'`（北京时间 `07:00`）。
- 入口脚本：`scripts/fetch_and_push.py`，数据源定义于 `config/feeds.json`（AI、科技、财经、国际、通信、审计共 6 类 20 源）。
- GitHub Secrets（仅名称，严禁写入代码或文档）：`FEISHU_WEBHOOK`、`KIMI_API_KEY`。

## 安全与仓库卫生约定

1. **严禁硬编码密钥或飞书 Webhook**：`test_webhook.py` 仅从环境变量 `FEISHU_WEBHOOK` 读取，且默认 dry-run（须显式传 `--send` 才会发出请求）。
2. 如需彻底退役本仓库，建议确认不再使用后清理仓库残留 Secrets 并将仓库设为 Archived。
3. 严禁提交 `__pycache__/` 或 `.pyc` 编译缓存文件。

## 本地验证（只读安全检查）

```bash
python -m unittest discover -s tests -v
```
