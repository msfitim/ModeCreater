# GitHub 首页编辑与发布

[返回首页](../README.md) · [使用说明](getting-started.md) · [来源及许可边界](sources.md)

**这份是内部展示包。** 有完整月兔渲染，原画及生成模型的展示许可尚待核查。请用不含角色画面的独立候选包准备公开仓库。不要只删除本提示就直接发布。

## 更新已有的 ModeCreater 仓库

1. 在 `main` 根目录核对并提交这次改动。首页、安装说明和技能入口都应能打开相应的 `LICENSE.md`。不要把完整 ZIP 或离线 HTML 提交到仓库。
2. 运行下方的打包与复核命令。工具会比较仓库根目录和 `skills/model-character/` 内的许可，并检查下载包内的副本。
3. 在 [Releases](https://github.com/msfitim/ModeCreater/releases) 编辑 v6.0.0 草稿，确认标签将指向包含本次更新的提交。删除草稿的旧附件，上传新构建的 `downloads/model-character-v6.skill`，确认只剩一份同名附件。仓库文件与草稿附件需分别更新。
4. 在发布说明中附上本页末尾的许可摘要并保存草稿。检查公开展示权限后再决定何时发布。公开仓库中的图片、历史提交与 Release 草稿分别管理。

## 第一次放到 GitHub

1. 解压仓库包，打开后应直接看到 `README.md`、`LICENSE.md`、`assets/`、`skills/`、`downloads/`、`docs/`、`examples/`、`tools/` 和 `requirements-optional.txt`。只上传里面的文件和目录。不要把外层 ZIP 当作仓库首页，也不要上传离线编辑器、工作盘、模型、用户图片或密钥。
2. 在你控制的账号下新建空仓库，名称可用 `ModeCreater`。建议先以 Private 核对内容，暂时不要自动初始化 README。已有仓库先确认分支和同名文件，避免覆盖协作者的修改。
3. 选择空仓库的 **uploading an existing file**，或已有仓库的 **Add file → Upload files**，将解压后的全部内容一起拖入。确认根目录层级和文件名，提交说明可写 `Add Model Character v6 and Lunara comparison`。受保护分支按仓库要求发起合并请求。
4. 打开仓库首页检查首图、相对链接和下载按钮。GitHub 浏览器上传目前每批最多 100 个文件，单文件最多 25 MiB。本包低于两项上限。对外开放前再核查许可、所有者及可公开范围。

## 页面哪里可以改？

| 你看到的位置 | 到哪里编辑 | 建议文案或操作 |
| --- | --- | --- |
| 首页大标题及介绍 | 根目录 `README.md` | 在首张动图下面修改居中的标题、产品介绍和入口文字。首屏的主标题已经排在动图内，需随图更换 |
| 对比图 | `assets/campaign/` 与 README 中的图片路径 | 路径相对于当前 Markdown 文件，注意大小写。换图后复查图注、统计与版本 |
| 右侧 About | 仓库主页 About 旁齿轮 | 从对话到三视图、Blender 建模与 UE5 验收。用月兔的两版实测，拆解跨视图误差与分层制作。 |
| Topics | 同一设置面板 | `agent-skills` `blender` `unreal-engine` `character-design` `3d-modeling` `game-art` |
| 对外分享封面 | Settings → General → Social preview → Edit | 内部样张 `assets/lunara-profile.png` 为 1280 × 640，仅在核清授权后使用。 |
| 下载包 | `downloads/model-character-v6.skill` | 如改了技能源码，先重新打包再更新。若只改 README，无需重打技能 |
| 可选版本页 | Releases → Draft a new release | 新仓库可用标签 `v6.0.0`，检查标签未被占用。附件只选核对过的 .skill |

**广告长页**　按首屏眨眼、侧脸对照、同步转台、三阶段展示、毛束追踪和下载入口的顺序，六项素材位于 `assets/campaign/`。首屏为 `lunara-awakens.gif`，转台为 `orbit.gif`。替换眨眼时要保留眼睑闭合的关键帧，转台两侧要使用同一相机角度。更新下载文件名时，请同步全文的下载链接，包括底部整张横幅。

**改字**　点开根目录的 `README.md`，点击铅笔或 Edit，改 Markdown 后点 **Preview**。检查桌面和窄屏效果，再点 **Commit changes**，按仓库规则提交至分支或提出更改。

**换图**　先上传一张有展示授权的新图，例如 `assets/profile-v2.png`，把首页的图片行改成 `![月兔初版和最终版同机位侧脸](assets/profile-v2.png)`。在 `docs/` 的文件中引用同一张图需使用 `../assets/profile-v2.png`。替换主图时，另行更新 Social preview。删除 README 图片行不会清除已提交的图片或历史版本。

**修改技能**　先编辑 `skills/model-character/` 下的文件，检查新增内容的公开范围。仓库根目录运行以下命令。第一条会覆盖本仓库的下载包，第二条仅复核。

~~~sh
python tools/package_skill.py --build
python tools/package_skill.py
~~~

## Release 许可摘要

> **个人非商业学习与练习免费，商业使用须事先授权。** 本许可适用于 Skill，月兔模型、原画和宣传素材不随包授权。请阅读[许可全文](https://github.com/msfitim/ModeCreater/blob/main/LICENSE.md)，商业用途可通过[项目 Issues](https://github.com/msfitim/ModeCreater/issues)咨询。

## 可直接使用的发布说明

> Model Character v6 将角色设计、三视图审稿与分阶段建模放在同一条流程里。这次用月兔的两次交付展示一个具体问题——当侧视和背视画到同一束毛时，怎样避免在三维里多做一层？随附三组可运行的教学输入，以及两套参考蒙版下的轮廓对照数据。

[上传文件](https://docs.github.com/en/repositories/working-with-files/managing-files/adding-a-file-to-a-repository) · [在线编辑](https://docs.github.com/en/repositories/working-with-files/managing-files/editing-files) · [设置话题](https://docs.github.com/en/repositories/managing-your-repositorys-settings-and-features/customizing-your-repository/classifying-your-repository-with-topics) · [设置分享封面](https://docs.github.com/en/repositories/managing-your-repositorys-settings-and-features/customizing-your-repository/customizing-your-repositorys-social-media-preview)
