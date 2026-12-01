# 来源与外部依赖

## 本仓库包含的工作

`skills/internship-offer-workflow/` 为组合工作流、项目选型与简历改版约定，引用外部工具的能力和产物约定，不包含其爬虫、模型客户端或简历导出实现。

`skills/internship-project-strategist/` 是中文岗位研究与项目经历拟稿技能，改编自 [varunr89/resume-tailoring-skill](https://github.com/varunr89/resume-tailoring-skill)。原始 MIT 版权声明保留于该目录的 LICENSE，采用版本与具体改编范围保留于 references/provenance.md。

## 外部安装

`scripts/install.py` 仅实现从官方仓库获取固定版本并安装的逻辑，不包含这两个上游项目的代码或资源副本。截至2026-12-02检查，两个上游仓库均未提供许可证文件；boss-crawler 的README声明MIT但对应LICENSE文件缺失。本仓库不据此代为授权其再分发，使用条件应向各上游核实。

- [beautfulmt/GetOffer](https://github.com/beautfulmt/GetOffer)：简历与面试辅导。代码、模板和资源未随本仓库分发；请遵守上游公布的使用条件。本仓库的 MIT 不授予该项目的再分发许可。
- [zhansan379/boss-crawler-skill](https://github.com/zhansan379/boss-crawler-skill)：招聘采集、匹配与发送。代码和运行资源未随本仓库分发；使用条件、配置和许可证以其上游为准。

上述项目独立维护，未表示对本组合技能或其输出的认可。用户生成的履历、照片、公司数据和账号凭据不属于本仓库示例内容。
