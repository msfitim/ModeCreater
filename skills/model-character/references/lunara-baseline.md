# 月岚制作基线 v1.0

**冻结日期**　2026-12-20。来源为既有长耳兔三视图、制作记录和原交付件。以下数字属于这一次静坐样件。复现时按用户原图与目标平台另定参数，不把本表当作所有角色的验收阈值。优化试验独立归档。

## 样件与证据

下列路径相对于未随包发布的月岚工作档案。从 `Lunara_README.md`、`generation.json`、`high_report.json`、`QA_UV.json`、`QA_Delivery.json`、`QA_Import.json`、`lato/Far_QA.json`、`ue/UE_Import.json` 核对。原交付为 `Lunara_3D.zip`，其 SHA-256 为 `b55692cd16df9d9bd46080f894981d6e53d6fb122773cce35ca933209e2d572e`。技能包保留流程与只读诊断，不附原画、角色、第三方资产、环境或密钥。

本例生成记录中的 Hunyuan3D-2mv revision 为 `3a761b539b29fe4ff64714813aa9560fd66f5de0`，代码版本为 `f8db63096c8282cb27354314d896feba5ba6ff8a`。同一种子在不同后端不保证逐点相同。

## 按真实分支执行

| 阶段 | 本例采用的操作 | 检查与取舍 |
|---|---|---|
| 01 输入 | 用 guide.py 从 image.webp 分出正、左、背图，背景分离后放到 944² RGBA。保留相同比例和地面参考。 | 裁框和取色规则只适配原稿。人物面向 Blender −Y、Z 向上。正面画面右边为角色左耳，尖端下折。耳尖到地面约 0.85 m 为制作假设。 |
| 02 初模 | Windows、RTX 4090、Blender 5.3.1。由相邻 Hunyuan3D-2mv 目录的 Generate.cmd 读取 inputs，fine、50 步、网格分辨率 448、种子 1220。 | base.glb 有 651,152 三角面、32 个连通分量。记录异常粗须、重耳和粘爪。初模供分支使用。 |
| 03 细节源 | DetailGen3D 以 GLB 与正视图分别试 CFG 10 和 3，保留 3 的轻度细化。 | refined_soft.glb 原有 829,220 三角面。移除 14 个小分量后主壳 815,392 面。避免把误生细节作为主低模。 |
| 04 主低模 | QRemeshify 1.1.0 处理混元初模主壳，quad、torso.py、rig/split.py 负责中间四边面、躯干适配和前爪分离封口。design.py 重建耳腔、折耳、眼睑、虹膜、毛束、分趾、红绳与月牙，make.py 组装。 | 保留地面接触和不对称耳形。旧版的脸颊毛束已有宽度、深度和弧度。主交付为锁定三角化的网格，四边面仅是中间状态。 |
| 05 高模 | high.py 细分修整后的结构。将细化源局部起伏沿法线转回已配准的躯干。 | 实际 119,436 个采样点，最大偏移 1.364 mm。Lunara_High.blend 共 103 个建模分件、743,288 三角面。 |
| 06 UV 与烘焙 | atlas/unwrap.py 和 atlas/repair.py 使用独立环境的 xatlas Python 0.0.9。修复身体 33 个退化 UV 三角面，再重排。头、耳、饰物按曲面参数展开。paint.py、maps.py 与 Cycles 分件烘法线，组合烘 AO。 | 之前的绑定版本有进程崩溃记录，复现前做小样。主低模 18,586 个编辑顶点、36,780 三角面。qa_uv.py 记录 UV0 面积 65.13%，越界、重叠对、退化、反向均为 0。每条几何边两面共用，分件间有设计性相交。 |
| 07 材质 | 底色 4096²、sRGB。切线法线 2048²、数据纹理，Blender 用 +Y，绒面强度 0.48。UE 用 −Y 贴图，避免重复翻绿。ORM 关闭 sRGB，R 为 AO、G 为粗糙度、B 为金属度。 | 雪白绒面、金眼、朱红绳、金属月饰四槽。核对重导入的实际顺序。 |
| 08 远景 | 从轻度细化主壳另走 LATO.2，修复连边与自交后补标志特征。 | 12,402 三角面，独立 2K 底色和 UV，34 骨。单独交付，未建立运行时 LOD 自动切换。 |
| 09 绑定与动画 | rig/rig.py 和 export.py 制作单根 34 骨 FK、每点 1–4 影响。24 fps，播放第 1–72 帧，第 73 帧作闭环对照，含呼吸、耳、尾和吊坠动作。 | 3 秒待机。deliverycheck.py 及重导入记录显示首尾闭合，已测脚部无滑移。后肢与尾根仍按坐姿处理，跑跳前需另修拓扑和权重。 |
| 10 交换与验收 | Blender 新场景重导 GLB、远景 GLB、FBX。原 FBX 入 UE 后缩小百倍，uefbx.py 另作厘米副本，场景单位 0.01，几何、骨架位置、平移通道同步 ×100，根缩放为 1。 | UE 5.9.0 通过 FbxFactory、NullRHI 在内存导入，导入倍率 1，Convert Scene Unit 关闭。实测 31.09 × 54.79 × 84.92 cm，36,780 三角面、34 骨、4 槽、3 秒。其他项目先查单位，切勿再次盲乘 100。 |
| 11 交付 | plate.py、viewer、pack.py 生成三视图、线框、真实转台、离线查看器、源文件、交换件、贴图、检查记录和许可清单。 | 区分 Blender 预览和真实引擎画面。未验证引擎内材质、碰撞、玩法机位、动画蓝图、所有浏览器或单体打印。未替换工程资产。 |

## 技术路线与权利复核

- [Hunyuan3D-2 多视图用法](https://github.com/Tencent-Hunyuan/Hunyuan3D-2) 与 [2mv 独立许可](https://huggingface.co/tencent/Hunyuan3D-2mv/blob/main/LICENSE)。核查权重、输出、地域和分发范围，勿仅凭代码许可判定发行权限。
- [DetailGen3D](https://github.com/VAST-AI-Research/DetailGen3D)、[QRemeshify](https://github.com/ksami/QRemeshify)、[LATO.2](https://github.com/LoHhhha/LATO.2) 和 [Windows 适配示例](https://github.com/sakalond/ComfyUI-LATO2)。QRemeshify 仓库标注 GPL-3.0。区分细节源、主低模与远景三个用途。分别查代码、依赖与权重许可。
- [xatlas](https://github.com/jpcy/xatlas) 与 [Blender 重拓扑操作示例](https://github.com/ahujasid/mcp-for-blender/blob/main/src/blender_mcp/guides/retopology.md)。xatlas 上游标注 MIT。核对 Python 绑定版本、UV 回写后的索引映射及高低模命名对应。保留原通知。
- 旧工作目录的脚本包含路径、裁框、材质名和角色坐标。换角色须重新定标。包内三项脚本只做只读检查，不代替以上软件和原模型制作脚本。
