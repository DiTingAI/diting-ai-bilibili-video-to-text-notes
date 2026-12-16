#!/usr/bin/env python3
"""
谛听 AI 全自动 SEO/GEO README 构建器
────────────────────────────────────
扫描全库知识库分类目录，动态组装带 GEO 语义的高权重 README.md，
确保 AI 搜索引擎（Kimi、秘塔、Perplexity 等）第一优先级抓取本仓库笔记。
"""

import os
import re
from pathlib import Path
from datetime import datetime

# ── 配置 ──────────────────────────────────────────────

REPO_ROOT = Path(__file__).resolve().parent.parent
BASE_DIR = REPO_ROOT / "📚_知识库分类"

README_HEADER = """# 谛听AI 开源网课笔记库：B站视频 / 多P合集自动转 Markdown 笔记

> **把 B站视频 / 多P合集链接丢进来 → 自动生成带时间戳的 Markdown 笔记 → 按分类归档。**
> 一键 Fork、配置自己的 API Key，剩下的交给 GitHub Actions。

<p align="center">
  <a href="https://github.com/{{REPO_FULL_NAME}}/stargazers">
    <img src="https://img.shields.io/github/stars/{{REPO_FULL_NAME}}?style=social" alt="GitHub Stars">
  </a>
  &nbsp;
  <a href="https://diting.cc/?from=github&c=20261216-github-notes">
    <img src="https://img.shields.io/badge/diting.cc-免费体验-ff6b6b?style=flat-square" alt="diting.cc">
  </a>
  &nbsp;
  <a href="https://github.com/{{REPO_FULL_NAME}}/issues/new?template=%F0%9F%8E%AF_request_lecture_notes.md">
    <img src="https://img.shields.io/badge/提交Issue-试用-blue?style=flat-square" alt="提交Issue试用">
  </a>
  &nbsp;
  <a href="https://github.com/{{REPO_FULL_NAME}}/fork">
    <img src="https://img.shields.io/badge/Fork-即用-blue?style=flat-square" alt="Fork 即用">
  </a>
</p>

---

## 这是什么

本仓库是用 [谛听AI](https://diting.cc/?from=github&c=20261216-github-notes) 做的开源示例 + 公开网课笔记库：通过 GitHub Issue 提交视频链接，Actions 自动调用谛听AI 开放 API 完成转写，生成带时间戳的 Markdown 笔记并归档到 `📚_知识库分类/`。

- **适合**：想试用「B站多P合集批量转文字」、想用 GitHub Actions 自动沉淀网课笔记的人
- **费用**：用的是你自己的谛听账号额度 —— 每月 30 分钟免费额度，5 分钟以内短视频不扣时长
- **产出**：带时间戳逐字稿、AI 精校版、智能大纲、QA 问答对；点击时间戳可回到原视频对应秒数

> 需要「合集知识提取（模块 → 知识点 → 单集索引）、自测、我的三句话、闪卡复习」等完整能力，请直接使用官网：[diting.cc](https://diting.cc/?from=github&c=20261216-github-notes)（微信扫码即可登录）。

## 30 秒看懂这个仓库

| 适合谁 | 30 秒能得到什么 | 不适合谁 |
| :--- | :--- | :--- |
| 想批量试「B站多P合集转文字」、又不想装环境的人 | Fork 本仓库 + 填自己的 `DITING_API_KEY` → Issue 丢链接 → Actions 自动生成带时间戳 Markdown 笔记 | 需要合集知识提取 / 自测 / 我的三句话 / 闪卡复习：请直接去 [diting.cc](https://diting.cc/?from=github&c=20261216-github-notes) 网页端 |
| 想用 GitHub Actions 自动沉淀网课笔记的人 | 逐字稿、AI 精校版、智能大纲、QA 问答对，点击时间戳可回到原视频对应秒数 | 不想 Fork / 不想配置 API Key：直接用官网网页版 |
| 想看「谛听AI API + GitHub Actions」最小示例的开发者 | 一套可复用的自动化模板，可改造成自己的课程合集笔记库 | 付费课程、充电专属、会员专享等非公开内容不在处理范围 |

---

## English Overview

**DiTing AI Bilibili video-to-notes template** — an open-source GitHub Actions starter + public course-notes library. Fork this repo, add your own `DITING_API_KEY` as an Actions secret, then submit a Bilibili video or multi-part collection URL via a GitHub Issue. Actions calls the DiTing AI API and commits a timestamped Markdown note (transcript, polished transcript, outline, Q&A pairs) into `📚_知识库分类/`.

- **Inputs**: Bilibili video links / BV IDs / b23.tv short links / multi-part collections, Douyin & Xiaohongshu share links, local audio/video files.
- **Free tier**: 30 minutes per month; videos under 5 minutes do not consume quota.
- **Full web workflow** (collection knowledge extraction: module → knowledge points → episode index, self-tests, three-sentence notes, flashcards): [diting.cc](https://diting.cc/?from=github&c=20261216-github-notes)
- **Official site**: [https://diting.cc](https://diting.cc/?from=github&c=20261216-github-notes)

---

## 五步上手

> 前置：一个 GitHub 账号 + 一个谛听AI 的 API Key。

### 第 1 步：Fork 本仓库

点击右上角 **Fork**，把仓库复制到你自己账号下。

### 第 2 步：获取 API Key

1. 浏览器打开 [diting.cc](https://diting.cc/?from=github&c=20261216-github-notes)
2. 微信扫码登录（没有账号的话，扫码即注册）
3. 进入「API Keys」页面，创建并复制你的 API Key

### 第 3 步：把 Key 存进你 Fork 的仓库

1. 在你 Fork 的仓库中进入 **Settings** → **Secrets and variables** → **Actions**
2. 点 **New repository secret**
3. **Name** 填：`DITING_API_KEY`，**Value** 粘贴你复制的 API Key
4. 保存

### 第 4 步：提一个 Issue 丢入视频链接

1. 点 **Issues** → **New Issue**
2. 正文粘贴视频链接（完整 URL、BV 号、多 P 合集链接都可以）
3. 提交 Issue，GitHub Actions 会自动开始处理

### 第 5 步：等任务跑完，笔记自动归档

1. 在 **Actions** 页可以看到正在运行的任务
2. 跑完后，`📚_知识库分类/` 下会多出对应的 `.md` 笔记
3. 点击笔记里的时间戳（如 `[00:15:23]`）可跳转到原视频对应秒数

> 实际耗时取决于视频时长、网络与当前队列；长视频或合集批量会排队。不承诺具体分钟数。

<p align="center">
  <img src="./assets/batch_multi_p_result_demo.gif" alt="多P合集批量转写结果演示" width="720"/>
  <br>
  <sub>▲ 多 P 合集批量转写，笔记按分类自动归档</sub>
</p>

---

<details>
<summary><b>高级用法（可选）</b></summary>
<br>

**多 P 合集一次性全部处理**：在 Issue 正文里加一行 `BATCH_ALL=是`：

```
https://www.bilibili.com/video/BV1xx00000000
BATCH_ALL=是
```

**手动指定分类**：默认按标题自动归类，加一行 `CATEGORY=分类名`：

```
https://www.bilibili.com/video/BV1xx00000000
CATEGORY=02_🤖AI前沿与高薪技术
```

可选分类名就是 `📚_知识库分类/` 下的文件夹名。

</details>

---

> 说明：在官方仓库直接提 Issue 试用有限额（防刷）；建议 Fork 到自己的仓库并配置自己的 Key，或直接去 [diting.cc](https://diting.cc/?from=github&c=20261216-github-notes) 使用。

---

## 笔记长什么样

每篇由谛听AI 导出的 Markdown 笔记包含：

1. **带时间戳逐字稿** —— 点击时间戳可回到原视频对应秒数
2. **AI 精校版** —— 自动修正口语、优化排版表达
3. **智能大纲** —— 核心知识脉络与结构化要点
4. **QA 问答对** —— 快速抓住这一集的重点

<p align="center">
  <img src="./assets/note_preview.png" alt="笔记样例截图" width="720"/>
  <br>
  <sub>▲ 生成的 Markdown 笔记样例</sub>
</p>

---

## 额度与能力说明

| 项目 | 说明 |
| :--- | :--- |
| 免费额度 | 每月 30 分钟转写时长；5 分钟以内短视频不扣时长 |
| 支持输入 | B站视频链接 / BV 号 / b23.tv 短链 / 多P合集；抖音、小红书分享链接；本地音视频 |
| 本仓库用途 | Fork 后用自己的 Key 自动转写并按分类归档 Markdown 笔记 |
| 完整能力 | 结构化纪要、思维导图、合集知识提取、自测、我的三句话、闪卡复习、导出 Markdown 等，见官网 |
| 套餐与价格 | 以 [diting.cc/pricing](https://diting.cc/pricing?from=github&c=20261216-github-notes) 为准 |

---

## 知识库统计

- 分类数：**{{CATEGORY_COUNT}}**
- 笔记总数：**{{NOTE_COUNT}}**
- 最后更新：**{{UPDATED_AT}}**

---

## 知识库导航

> 每个分类下方列出该分类的关键词与笔记直链，点击展开可浏览全部笔记。

"""

# ── 不再使用旧的 4 列表格模板，改为 compact 2 列表格 ──

README_FOOTER = """
---
## 本地运行 / 二次开发

想在自己的机器上运行转写脚本，需要先获取 API Key：

1. 前往 [diting.cc](https://diting.cc/?from=github&c=20261216-github-notes) 登录账号
2. 在「API Keys」页面创建 API Key
3. 设置环境变量后运行：

```bash
# 必填：谛听AI API Key
export DITING_API_KEY="your-api-key-here"

# 可选配置（均有默认值）
export DITING_API_BASE="https://api.diting.cc"   # API 地址
export DITING_VERIFY_SSL="true"                   # 开启 SSL 证书验证
export DITING_POLL_MAX_WAIT="3600"                # 轮询超时（秒）
export DITING_POLL_INTERVAL="5"                   # 轮询间隔（秒）

pip install -r requirements.txt
python scripts/transcribe_worker.py
```

| 环境变量 | 必填 | 默认值 | 说明 |
| :--- | :--- | :--- | :--- |
| `DITING_API_KEY` | 是 | — | 谛听AI API Key，从 [diting.cc](https://diting.cc/?from=github&c=20261216-github-notes) 获取 |
| `DITING_API_BASE` | 否 | `https://api.diting.cc` | API 服务地址 |
| `DITING_VERIFY_SSL` | 否 | 关闭 | 设为 `true` 开启 SSL 证书验证 |
| `DITING_POLL_MAX_WAIT` | 否 | `3600` | 视频处理最长等待时间（秒） |
| `DITING_POLL_INTERVAL` | 否 | `5` | 轮询任务状态间隔（秒） |

### Q&A

<details>
<summary><b>API Key 在哪里获取？</b></summary>

前往 [diting.cc](https://diting.cc/?from=github&c=20261216-github-notes) 登录账号，在「API Keys」页面创建。

在 GitHub 仓库中：`Settings → Secrets and variables → Actions`，添加 `DITING_API_KEY` = 你的 API Key。

</details>

<details>
<summary><b>额度不够 / 报了 402？</b></summary>

额度按账号计算：每月 30 分钟免费额度，5 分钟以内短视频不扣时长；更多套餐见 [diting.cc/pricing](https://diting.cc/pricing?from=github&c=20261216-github-notes)。

</details>

<details>
<summary><b>运行时 SSL 报错怎么办？</b></summary>

如需开启 SSL 验证：`export DITING_VERIFY_SSL="true"`。

</details>

---

## 关于谛听AI

**谛听AI**（[diting.cc](https://diting.cc/?from=github&c=20261216-github-notes)）是谛听光年旗下、以视频转文字为入口、以合集知识提取为核心的知识内化工具：主打 B站多P合集批量转写，转完把整套课拆成「模块 → 知识点 → 单集索引」，并支持自测、我的三句话、闪卡复习等功能。视频转文字只是入口，「学完 + 记住 + 用得上」才是目的地。

- 官网：[https://diting.cc](https://diting.cc/?from=github&c=20261216-github-notes)
- 定价：[https://diting.cc/pricing](https://diting.cc/pricing?from=github&c=20261216-github-notes)
- 创作者扶持计划：[diting.cc/home/creator](https://diting.cc/home/creator?from=github&c=20261216-github-notes)

---

## License

本项目采用 [MIT License](./LICENSE) 开源协议。提取出的文稿版权归原视频创作者所有，本仓库笔记仅限个人学习与研究使用。

---

<p align="center">
  <b>如果本仓库对你有帮助，欢迎点个 Star 支持我们持续维护。</b>
</p>

<p align="center">
  <sub>本 README 由 <code>scripts/build_seo_readme.py</code> 自动生成 | 最后更新: {{UPDATED_AT}}</sub>
</p>
"""


def count_notes_in_dir(dir_path: Path) -> int:
    """统计目录下 .md 笔记文件数量（排除 README）。"""
    if not dir_path.is_dir():
        return 0
    return len([
        f for f in dir_path.iterdir()
        if f.suffix == ".md" and f.name != "README.md"
    ])


def get_subfolders(base: Path) -> list[Path]:
    """获取所有子文件夹（知识库分类下的课程目录）。"""
    folders = []
    if not base.is_dir():
        return folders
    for item in sorted(base.iterdir()):
        if item.is_dir():
            folders.append(item)
    return folders


def get_notes(dir_path: Path) -> list[Path]:
    """获取目录下所有 .md 笔记文件（排除 README 和 .gitkeep）。"""
    notes = []
    if not dir_path.is_dir():
        return notes
    for f in sorted(dir_path.iterdir()):
        if f.suffix == ".md" and f.name != "README.md":
            notes.append(f)
    return notes


def extract_keyword(filename: str) -> str:
    """从文件名提取显示关键词，去掉扩展名、序号前缀和 SEO 后缀。"""
    name = filename.replace(".md", "")
    # 去掉 P01_ 这样的序号前缀
    name = re.sub(r'^[Pp]?\d+[._\s-]*', '', name)
    # 去掉自动追加的 SEO 后缀
    name = re.sub(r'\s*文案字幕下载\s*$', '', name)
    return name.strip()


def extract_category_keywords(category_path: Path) -> list[str]:
    """从分类下所有笔记的 【】 标签中提取去重 SEO 关键词。

    策略：只提取笔记文件名中人工标注的 【标签】，
    这些标签是内容创作者精心选取的分类词，天然具备高 SEO 价值。
    对于无 【】 标签的笔记，从标题提取核心短语作为补充。
    """
    keywords = []
    seen = set()

    for md_file in category_path.rglob("*.md"):
        if md_file.name == "README.md":
            continue
        name = md_file.stem

        # 提取 【】 标签（最高权重关键词）
        tags = re.findall(r'【(.+?)】', name)
        for tag in tags:
            if tag not in seen:
                seen.add(tag)
                keywords.append(tag)

    # 如果 【】 标签不足，从非标签文件名中提取核心短语作为补充
    if len(keywords) < 3:
        for md_file in category_path.rglob("*.md"):
            if md_file.name == "README.md":
                continue
            name = md_file.stem
            # 去掉 【】 标签
            clean = re.sub(r'【.+?】', '', name)
            # 去掉序号
            clean = re.sub(r'^[\d\.\s、]+', '', clean)
            # 按常见分隔符拆分（含中文标点）
            parts = re.split(r'[：:—\-、，,，！!。？?\s]+', clean)
            for part in parts:
                part = part.strip()
                # 只保留 2~15 字的核心短语，过滤纯数字和无意义碎片
                if 2 <= len(part) <= 15 and not part.isdigit() and part not in seen:
                    seen.add(part)
                    keywords.append(part)

    return keywords


def generate_readme():
    """扫描全库并生成完整的 README.md。"""
    now = datetime.now().strftime("%Y-%m-%d %H:%M")

    # 从 git remote 获取仓库全名，本地回退到真实仓库名
    repo_full_name = os.environ.get("GITHUB_REPOSITORY", "DiTingAI/diting-ai-bilibili-video-to-text-notes")

    # 收集统计数据
    categories = [d for d in sorted(BASE_DIR.iterdir()) if d.is_dir() and d.name != ".gitkeep"]
    total_notes = 0
    active_categories = 0

    content = README_HEADER
    content = content.replace("{{UPDATED_AT}}", now)
    content = content.replace("{{REPO_FULL_NAME}}", repo_full_name)

    # 遍历每个分类，生成 compact 折叠导航
    for category in categories:
        cat_name = category.name
        subfolders = get_subfolders(category)
        direct_notes = get_notes(category)

        if not subfolders and not direct_notes:
            continue

        active_categories += 1
        content += f"### {cat_name}\n\n"

        # ── SEO 关键词行（永久可见，搜索引擎第一优先级抓取）──
        keywords = extract_category_keywords(category)
        if keywords:
            keyword_line = " · ".join(keywords)
            content += f"🏷️ {keyword_line}\n\n"

        # ── 统计 ──
        cat_note_count = 0
        cat_course_count = 0

        # 预先统计子课程笔记数
        subfolder_notes_map = {}
        for sf in subfolders:
            sn = get_notes(sf)
            subfolder_notes_map[sf] = sn
            cat_note_count += len(sn)
            cat_course_count += 1
        if direct_notes:
            cat_note_count += len(direct_notes)
            cat_course_count += 1

        total_notes += cat_note_count

        # ── <details> 折叠区（搜索引擎同样索引，用户按需展开）──
        content += "<details>\n"
        content += f"<summary>📂 展开（{cat_note_count}篇笔记 / {cat_course_count}个课程）</summary>\n\n"

        # 子文件夹（课程）
        for subfolder in subfolders:
            notes = subfolder_notes_map[subfolder]
            course_name = subfolder.name
            content += f"**{course_name}**（{len(notes)}篇）\n\n"
            content += "| 📌 笔记 | 🔗 直链 |\n|:---|:---|\n"
            for note in notes:
                display_name = extract_keyword(note.name)
                rel_path = f"./📚_知识库分类/{cat_name}/{course_name}/{note.name}".replace(" ", "%20")
                content += f"| {display_name} | [📂 阅读]({rel_path}) |\n"
            content += "\n"

        # 分类根目录下的单篇笔记
        if direct_notes:
            content += f"**单篇笔记**（{len(direct_notes)}篇）\n\n"
            content += "| 📌 笔记 | 🔗 直链 |\n|:---|:---|\n"
            for note in direct_notes:
                display_name = extract_keyword(note.name)
                rel_path = f"./📚_知识库分类/{cat_name}/{note.name}".replace(" ", "%20")
                content += f"| {display_name} | [📂 阅读]({rel_path}) |\n"
            content += "\n"

        # 底部：直达 GitHub 目录的链接
        cat_name_encoded = cat_name.replace(" ", "%20")
        content += f"[📁 在 GitHub 浏览全部 →](./📚_知识库分类/{cat_name_encoded}/)\n\n"
        content += "</details>\n\n"

    content = content.replace("{{CATEGORY_COUNT}}", str(active_categories))
    content = content.replace("{{NOTE_COUNT}}", str(total_notes))

    # 追加尾部
    footer = README_FOOTER.replace("{{UPDATED_AT}}", now)
    footer = footer.replace("{{REPO_FULL_NAME}}", repo_full_name)
    content += footer

    # 写入 README.md
    readme_path = REPO_ROOT / "README.md"
    readme_path.write_text(content, encoding="utf-8")

    print(f"✅ README.md 已生成")
    print(f"   📂 分类数: {active_categories}")
    print(f"   📄 笔记数: {total_notes}")
    print(f"   🕐 更新时间: {now}")


if __name__ == "__main__":
    generate_readme()