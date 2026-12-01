# Internship Offer Workflow

一个面向中文实习求职的统一 Agent Skill 入口：从 GitHub 项目选型、真实经历整理和旧简历改版，衔接到岗位匹配与投递预览。一次安装四项组件，日常只调用 `$internship-offer-workflow`。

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
| [GetOffer](https://github.com/beautfulmt/GetOffer) | 安装器从官方获取 | 简历、JD 定制、面试准备与复盘 |
| [boss-crawler](https://github.com/zhansan379/boss-crawler-skill) | 安装器从官方获取 | BOSS 岗位采集、匹配、材料生成与发送 |

两个外部项目独立维护，不随本仓库重新分发。安装器从各自官方仓库获取固定提交，保留其资源，不将本机已有简历或登录数据复制到其他位置。它们的许可证、运行环境、费用与服务配置以各自项目为准；引用不代表上游作者背书。

## 安装到 Codex

### 推荐：一键安装完整工作流

需要 Python 3.9+ 和 Git。在准备存放源码的目录运行，Windows 可使用 `python`，macOS/Linux 通常使用 `python3`：

```bash
git clone https://github.com/sunset051216/internship-offer-workflow.git
cd internship-offer-workflow
python scripts/install.py --dry-run
python scripts/install.py
```

默认安装到 `$CODEX_HOME/skills`；未设置时使用 `~/.codex/skills`。可用 `--dest <技能根目录>` 指定位置。预览不联网、不写文件；正式安装先获取并验证两个上游的固定版本，再复制四项技能。任何同名目标存在时直接停止，不覆盖、不合并用户数据。此安装器不负责升级已有技能，旧目录需要先由使用者检查和备份。

固定上游版本：GetOffer `f1dbf109ff37ee178583fc450ec5c19c6432edf8`；boss-crawler `122e6f632c97ab48103ff0eeef8ce976f482f28e`。安装的是技能文件；BOSS 的 Python 运行依赖、Chrome、模型配置和登录仍需按上游文档准备，安装器不会发起模型请求或投递。

这是一套统一入口、模块化加载的安装包，不把四份技能正文拼成一个巨大的 SKILL.md。只有当前阶段需要的模块才会被读取。

### 可选：手工安装本仓库的两项技能

下面是替代方法，不需要在一键安装后重复执行。它只复制本仓库文件，外部依赖另外安装。目标已有同名技能时先检查版本和备份，不直接覆盖。

#### Windows PowerShell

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

#### macOS / Linux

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

### 手工安装时的外部依赖

使用一键安装器时，两个上游的技能文件已经就位，无需重复克隆。选择手工安装时，遵循 [GetOffer 安装说明](https://github.com/beautfulmt/GetOffer#安装)，将整个 `skills/get-offer/` 安装到同一技能根目录，保留其模板与脚本。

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

运行安装器测试：`python -m unittest discover -s tests -v`。覆盖预览无写入、同名目录保护、下载失败不写安装目标和资源复制。另在临时技能目录进行固定上游版本的真实下载与四项组件安装检查。

本仓库进行技能结构、本地引用和只读情景审查。BOSS 材料衔接曾用临时虚构样本核对消费者读取字段；这不代表跨所有上游版本的兼容性，也不代表实际网站投递、模型调用或 PDF 导出已经端到端验证。

## 许可证与来源

组合技能使用 [MIT License](LICENSE)。项目规划技能保留原有 MIT 声明及[二创来源](skills/internship-project-strategist/references/provenance.md)。外部依赖不受本仓库许可证重新授权，见 [来源说明](THIRD_PARTY_NOTICES.md)。
