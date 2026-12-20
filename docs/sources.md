# 资料来源、版本与适用范围

[返回首页](../README.md) · [发布前检查](publishing.md)

## 仓库设计参考

2026-12-20 核读以下公开示例，记录的是当时页面和样例的用途。未将第三方仓库的代码、插画、技能包或模型装入本分发包。

- [MengTo / Skills](https://github.com/MengTo/Skills) 的 [角色转面示例](https://github.com/MengTo/Skills/tree/main/agent-skills/game-development/character-turnaround-sheet) 与 [Wren 对照页](https://github.com/MengTo/Skills/blob/main/agent-skills/game-development/character-turnaround-sheet/assets/wren-sheets.jpg)，main，MIT。借鉴先展示一个真实角色的对比，再解释如何复用。月兔采用同条件两版比较，不使用第三方角色。
- [shuohao-skills / character-refs](https://github.com/eternityspring/shuohao-skills/tree/main/skills/character-refs)，v2.1.0，Apache-2.0。核读其输入、单图重出和版本关联。这里把上手路径放在首页，技术根据分到案例和参考页。
- [Agent Skills 格式说明](https://agentskills.io/specification) 和 [Anthropic 的打包示例](https://github.com/anthropics/skills/blob/main/skills/skill-creator/scripts/package_skill.py)。入口 `SKILL.md` 放在同名目录内。另附一份单根目录 ZIP 格式的 .skill。打包及复核脚本在本仓库独立实现。文件格式不保证所有客户端均有一键导入功能。
- [GitHub README 规则](https://docs.github.com/en/repositories/managing-your-repositorys-settings-and-features/customizing-your-repository/about-readmes) 和 [上传规则](https://docs.github.com/en/repositories/working-with-files/managing-files/adding-a-file-to-a-repository)。采用根目录首页与仓库内相对链接。发布前可在全新目录解压并执行本仓库的复核命令。

## 分发范围

- 本分发版源自建模 v6，保留 16 项技能文件。案例说明已去除本机项目目录，并澄清三个脚本的范围。与本机原件的差异仅在说明文字与换行格式。教学输入和页面材料位于技能目录外。
- 参考中的历史命令、版本与模型参数记录了单个样件的操作条件，不能当作通用性能承诺。外部链接和第三方许可可能变化，使用前应核对实际版本。
- 初版生成记录涉及 [Hunyuan3D-2mv 对应修订版许可](https://huggingface.co/tencent/Hunyuan3D-2mv/blob/3a761b539b29fe4ff64714813aa9560fd66f5de0/LICENSE)。许可中的 Territory 定义排除欧盟、英国和韩国，并对区域外使用、分发或展示输出及结果有限制。后续人工加工及衍生展示的适用范围需另行判断。公开前应分别核清原画、模型输出、角色形象及宣传图的权利。
- 本包没有为作者选择开源协议。第三方项目的许可不自动适用于本仓库。维护者可阅读 [GitHub 仓库许可说明](https://docs.github.com/en/repositories/managing-your-repositorys-settings-and-features/customizing-your-repository/licensing-a-repository)，再决定文档、代码和示例的授权范围。


## 广告版首页的构图参考

2026-12-20 核对公开项目的实际首页与提示词，仅参考内容编排。

- [pmndrs/react-three-fiber](https://github.com/pmndrs/react-three-fiber/blob/master/readme.md) 的 master 分支，MIT。参考页首横幅及运行示例动图，改用月岚原始待机序列展示效果。
- [Tencent-Hunyuan/Hunyuan3D-2](https://github.com/Tencent-Hunyuan/Hunyuan3D-2) 的 main 分支，Tencent Hunyuan 3D 2.0 Community License。参考横幅后集中放置入口的顺序。首页的产品入口指向本仓库技能包，未打包第三方推理服务、权重或图像。
- [MengTo/Skills 角色转面提示词](https://github.com/MengTo/Skills/blob/main/agent-skills/game-development/character-turnaround-sheet/SKILL.md) 的 main 分支，MIT。提取同一角色在不同视角保持标志物一致的原则。用月岚颊毛的同色追踪和魔法师怀表的左右归属说明应用方法。

广告素材使用仓库相对路径。演示页面按 Markdown 转换后的排版预览，真实 GitHub 页面会跟随站点主题、屏宽和动画偏好变化。
