# Internship Offer Workflow

一个面向中文实习求职的 Agent Skill：从 GitHub 项目选型、真实经历整理和旧简历改版，衔接到岗位匹配与投递预览。

适用于 Codex 等支持 `SKILL.md` 的助手。组合工作流本身是指令与交接约定，不是独立运行的招聘爬虫，也不保证拿到面试或 Offer。

## 能做什么

| 任务 | 输出 |
| --- | --- |
| 根据岗位方向寻找 GitHub 项目 | 仓库链接、源码与技术栈核查、可研究模块及限制 |
| 拟定项目示例 | 有明确虚构标识的项目文案与演练简历 |
| 整理真实项目经历 | 业务背景、个人动作、问题处理和成果表达 |
| 按旧简历换求职方向 | 优先保留照片、栏目结构和样式的简历改版 |
| 按 JD 定制 | 匹配分析、能力缺口与岗位版本 |
| BOSS 直聘匹配与投递 | 匹配报告、岗位材料、干跑清单和确认后的发送 |

用户可以从任意阶段开始。只改简历时，不要求先配置爬虫或模型 API。

## 技能组成

| 技能 | 本仓库是否包含 | 作用 |
| --- | --- | --- |
| `internship-offer-workflow` | 包含 | 路由、GitHub 选型、旧稿改版和跨技能交接 |
| `internship-project-strategist` | 包含 | 招聘要求研究、拟定项目与经历文案 |
| [GetOffer](https://github.com/beautfulmt/GetOffer) | 外部安装 | 简历、JD 定制、面试准备与复盘 |
| [boss-crawler](https://github.com/zhansan379/boss-crawler-skill) | 外部安装 | BOSS 岗位采集、匹配、材料生成与发送 |

两个外部项目独立维护，不随本仓库重新分发。它们的许可证、运行环境、费用与服务配置以各自项目为准；引用不代表上游作者背书。

## 安装到 Codex

以下操作只复制技能文件，不安装浏览器或调用模型。目标已有同名技能时先检查版本和备份，不直接覆盖。

### Windows PowerShell

在准备存放源码的目录中运行：

```powershell
git clone https://github.com/sunset051216/internship-offer-workflow.git

$offerSkillsDir = if ($env:CODEX_HOME) {
    Join-Path $env:CODEX_HOME 'skills'
} else {
    Join-Path $env:USERPROFILE '.codex/skills'
}
New-Item -ItemType Directory -Path $offerSkillsDir -Force | Out-Null

foreach ($offerSkillName in @('internship-offer-workflow', 'internship-project-strategist')) {
    $offerTarget = Join-Path $offerSkillsDir $offerSkillName
    if (Test-Path -LiteralPath $offerTarget) {
        throw "已存在：$offerTarget。请检查并备份旧版本后再安装。"
    }
    Copy-Item -LiteralPath (Join-Path './internship-offer-workflow/skills' $offerSkillName) -Destination $offerTarget -Recurse
}
```

### macOS / Linux

```bash
git clone https://github.com/sunset051216/internship-offer-workflow.git
offer_skills_dir="${CODEX_HOME:-$HOME/.codex}/skills"
mkdir -p "$offer_skills_dir"
for offer_skill_name in internship-offer-workflow internship-project-strategist; do
  if [ -e "$offer_skills_dir/$offer_skill_name" ]; then
    printf '目标已存在，请检查并备份：%s\n' "$offer_skills_dir/$offer_skill_name"
    break
  fi
  cp -R "internship-offer-workflow/skills/$offer_skill_name" "$offer_skills_dir/$offer_skill_name"
done
```

安装后在下一轮对话中调用；宿主未刷新时重新打开会话。其他助手请使用其实际支持的技能目录。

### 安装外部依赖

遵循 [GetOffer 安装说明](https://github.com/beautfulmt/GetOffer#安装)，将整个 `skills/get-offer/` 安装到同一技能根目录，保留其模板与脚本。

遵循 [boss-crawler 安装说明](https://github.com/zhansan379/boss-crawler-skill#readme)，将仓库作为 `boss-crawler/` 安装到同一技能根目录。首次使用该阶段前，按上游配置 Python 依赖、Chrome、登录态和模型端点。模型调用可能产生费用；不要将 API 密钥写进本仓库。

完整技能目录应为：

```text
<skills-root>/
  internship-offer-workflow/SKILL.md
  internship-project-strategist/SKILL.md
  get-offer/SKILL.md
  boss-crawler/SKILL.md
```

上游 BOSS 文件结构和命令可能变化。执行前以当前安装版本的阶段文档及脚本为准；本仓库的材料交接约定需要核对实际产物字段，不能假定存在外部稿件导入命令。

## 使用示例

```text
用 $internship-offer-workflow：
目标杭州 AI Agent 全栈实习。
从 GitHub 找一个 Java 数据平台和一个 Agent 评测平台，
核查源码与技术栈，说明适合研究哪些模块。
```

```text
用 $internship-offer-workflow：
按我提供的旧简历改成 Java AI Agent 方向，
保留照片和栏目结构，整合我已经完成的两个项目。
个人做过的模块和成果见附带说明。
```

```text
用 $internship-offer-workflow：
根据我的真实简历搜索杭州实习，按 JD 定制材料。
先给我看匹配报告、岗位、招呼语和附件，不发送。
```

没有实际项目时，也可以要求两个拟定项目和完整演练稿。演练材料与真实经历分别管理，不能自动转成投递事实。

## 设计约定

- 接受用户对实际项目经历的明确说明，个人职责按已确认范围组织，不反复质疑或堆砌问卷式占位。
- 区分平台功能、个人使用、代码调试和二次开发；不将开源平台全部能力写成个人原创。
- 原稿优先：保留已有照片与指定结构，局部改动不重写无关经历。
- 日期和成果来自实际信息，不能为了错开项目时间而编写月份。
- 简历生成、GitHub 研究和投递是不同阶段。真正发送前展示实际清单与材料，并取得确认。
- 简历、照片、账号、模型密钥和运行产物存放在仓库外，不作为开源示例。

## 验证范围

本仓库进行技能结构、本地引用和只读情景审查。BOSS 材料衔接曾用临时虚构样本核对消费者读取字段；这不代表跨所有上游版本的兼容性，也不代表实际网站投递、模型调用或 PDF 导出已经端到端验证。

## 许可证与来源

组合技能使用 [MIT License](LICENSE)。项目规划技能保留原有 MIT 声明及[二创来源](skills/internship-project-strategist/references/provenance.md)。外部依赖不受本仓库许可证重新授权，见 [来源说明](THIRD_PARTY_NOTICES.md)。
