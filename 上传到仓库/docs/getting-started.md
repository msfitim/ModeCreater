# 使用与检查

[返回首页](../README.md) · [完整技能入口](../skills/model-character/SKILL.md)

## 先确认用途

用自己的角色练习三视图或测试脚本，个人非商业学习免费。用本 Skill 接单、为商业游戏制作资产或提供收费工具前，请先取得授权。可在[项目 Issues](https://github.com/msfitim/ModeCreater/issues)说明预期用途，不要提交客户文件或密钥。详见[许可全文](../LICENSE.md)。

## 选一种使用方式

1. **导入文件**　打开 [model-character-v6.skill](../downloads/model-character-v6.skill)，用 GitHub 的原始文件下载按钮保存。仅在客户端明确支持导入这种 ZIP 格式的 .skill 时使用。
2. **使用目录**　从仓库复制整个 `skills/model-character/` 到客户端指定的技能目录，保持 `model-character/SKILL.md` 和三个子目录的相对位置。不要再套一层同名文件夹。按客户端说明重新加载并确认识别名称 `model-character`。
3. **人工执行**　直接阅读入口与对应参考，按阶段记录已确认项、授权范围、待测项和证据。单独运行脚本也无需安装技能。

技能包内含 1 份入口、1 份界面配置、11 份参考、3 个脚本和 1 份许可，共 17 个文件。它描述制作步骤，客户端需有相应的工具与文件权限。请先读来源可信的代码，只处理可信的自包含文件。新建项目宜保留只读原件。不要把密钥放进对话、示例或仓库。

## 三个可以直接试的委托

- **从零开始**　“我想做一位修理时间的魔法师。一步步问，每次只问一个影响最终轮廓的问题。先给我三个方向选款。”
- **拿已有设定做检查**　“我有一只左耳带缺口的机械狐。帮我比对正、左、背的缺口和尾根位置，区分错位和遮挡。只审图。”
- **静态装备**　“这是伸缩望远镜的定稿。保持当前伸缩状态，按同一比例补正、右、顶视图。右侧拨轮只有一个。交图后停止。”

## 复核脚本

在仓库根目录运行 `python tools/package_skill.py`。默认只比对技能源码与下载包，再检查三组教学输入的退出码。使用 Python 3.10 或以上，无需联网和额外模块。

| 脚本 | 输入与依赖 | 边界 |
| --- | --- | --- |
| [check_turnaround.py](../skills/model-character/scripts/check_turnaround.py) | 标注 JSON，标准库 | 检查相对高度和可见编号，不从图片自动找点。详见[格式说明](../skills/model-character/references/turnaround-checks.md) |
| [compare_views.py](../skills/model-character/scripts/compare_views.py) | Y 向上的 GLB 和已配准 RGBA 视图，NumPy、OpenCV、trimesh | 只评估静态网格轮廓。[示例命令](lunara.md) |
| [ear_probe.py](../skills/model-character/scripts/ear_probe.py) | 以上依赖及 SciPy，原版月岚文件 | 锁定特定源文件指纹。缺少该文件应跳过，不适用于其他角色 |

[可选依赖版本](../requirements-optional.txt) 来自 Python 3.10.9 下的计量环境，仅后两项需要。自行检查版本和平台后再决定是否在隔离环境中安装。没有建模软件时也可先试第一项。

## 理解退出码

- [views-ok.json](../examples/views-ok.json) 返回 0。三面耳根离地 94 px。未出现数值冲突，遮挡仍待复核。
- [views-conflict.json](../examples/views-conflict.json) 返回 1。只有右视图耳根 y 从 40 变为 52，离地为 82 px，差 12 px 超过示例的 3 px 容差。
- [views-incomplete.json](../examples/views-incomplete.json) 返回 2。故意删掉背面且无顶视图。输入不足不算通过。
