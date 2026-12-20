![Model Character v6 · 让笔下的它眨一次眼。月兔「月岚」R03 的三秒待机近景。](assets/campaign/lunara-awakens.gif)

<h2 align="center">你来定角色，AI 陪你逐步打磨。</h2>

<p align="center">用一句话说出想法，选轮廓，看三视图。<br>从 Blender 建模、绑定到 UE5 导入检查，每一步都能停下来审稿。</p>

<p align="center"><a href="downloads/model-character-v6.skill"><strong>获取建模 Skill v6</strong></a>　 · 　<a href="docs/getting-started.md">快速开始</a>　 · 　<a href="docs/lunara.md">月兔制作手记</a></p>

<p align="center">个人非商业学习免费　·　商用需事先获得授权　·　<a href="LICENSE.md">查看许可</a></p>

![月兔初版与最终版 R03 的同机位侧脸。看额头、下颌和一层层展开的颊毛。](assets/campaign/profile.png)

![两版月兔的 360° 同步转台。左为初版，右为 R03，按全身高度等比取景。](assets/campaign/orbit.gif)

![从纸上走到眼前。月兔正面原画、分层白模与着色成品。](assets/campaign/from-sketch.png)

![从不同角度确认同一束毛的位置。斜前、正侧和背面用四种颜色追踪每侧的四束颊毛。](assets/campaign/fur.png)

<h2 align="center">试着说出你脑海里的角色</h2>

> 请用 **$model-character** 帮我做一位修补时间的魔法师。他的左腰挂着一枚停走的怀表。先问我一个问题，再给我三个不同的剪影。等我选好，再画正、侧、背三视图。

[![下一位主角，由你来定。获取 Model Character v6 建模 Skill。](assets/campaign/start.png)](downloads/model-character-v6.skill)

<p align="center">技能包提供制作流程与检查脚本，不含月兔模型、生成模型权重或 API 密钥。<br><a href="https://github.com/msfitim/ModeCreater/issues">咨询商业授权</a></p>

<details>
<summary><strong>安装与使用</strong>　·　有三视图也可以直接开始</summary>

下载 [model-character-v6.skill](downloads/model-character-v6.skill)，在支持该格式的客户端中导入。也可以把仓库内 `skills/model-character/` 整个目录放入客户端的技能目录。绘图、三维制作和引擎检查分别需要对应的工具环境。

已有三视图时，试试这一句。

> 请用 $model-character 核对三张图里怀表的位置。以角色自身的左右为准，找出换边或遮挡不清的地方，先别建模。

[安装与示例](docs/getting-started.md) · [完整工作流](skills/model-character/SKILL.md)

</details>

<details>
<summary><strong>镜头背后</strong>　·　两版月兔怎样对照</summary>

对比采用两套已交付的近景 GLB。侧脸与转台由 Blender 重新渲染，按各自全身高度归一。眨眼取自 R03 待机序列。毛束颜色只用于追踪同一部件。月兔经过多轮制作与人工审稿，画面展示这一案例的成果。

R03 近景增加了几何细节，部分轮廓指标也有下降。UE5 已做指定的导入读回检查，目标关卡帧率与自动 LOD 尚未验证。

[实测与静态对照](docs/lunara.md) · [测量数据](examples/lunara-metrics.json)

</details>

<details>
<summary><strong>许可与展示范围</strong>　·　个人学习与商业项目</summary>

个人可以免费练习、修改并测试本 Skill。用于接单、商业游戏制作或收费服务前，请另行取得权利人授权。你独立创作的作品不会自动继承本许可。详见[个人非商业学习许可](LICENSE.md)。

月兔原画、模型和宣传图不随技能包授权。展示素材的公开使用权限待核，第三方内容适用各自条款。

[资料与许可](docs/sources.md) · [维护与发布](docs/publishing.md)

</details>
