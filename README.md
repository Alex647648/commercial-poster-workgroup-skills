# Commercial Poster Workgroup Skills

一套可独立安装的 Codex skills，用于把产品资料、市场痛点和视觉参考转成有戏剧性、产品准确、文字与画面一体设计的商用海报。

**7 个 skill｜完整案例参考｜可直接调用**

## 海报预览：戏剧化视觉参考

选用此前视觉表现更强的训狗器 V5 海报：巨型文字参与画面叙事，狗的动作、场景冲突和产品共同形成第一眼的视觉钩子。点击查看较大预览；它们是生成式概念图，并非精确的 SKU 商品摄影或可直接投放的权利、参数与报价证明。

| 声音过载：让 `LOUD` 成为可穿越的障碍 | 双犬场景：一只遥控器连接两只狗 |
| --- | --- |
| [![训狗器海报：金毛穿过碎裂的巨型 LOUD 字体，遥控器与接收器位于前景。](skills/commercial-poster-workgroup/assets/training-collar-v5/posters/01-loud.jpg)](skills/commercial-poster-workgroup/assets/training-collar-v5/posters/01-loud.jpg) | [![训狗器海报：两只狗从 TWO DOGS ONE REMOTE 字体前后跃出，一只遥控器和两只接收器位于前景。](skills/commercial-poster-workgroup/assets/training-collar-v5/posters/02-one-remote.jpg)](skills/commercial-poster-workgroup/assets/training-collar-v5/posters/02-one-remote.jpg) |
| 距离场景：`ROOM` 投下通向狗的视觉路径 | 户外泼水：水花与动作横穿画面 |
| [![训狗器海报：巨型 ROOM 字体与草地影子形成通向金毛的纵深，遥控器及接收器位于前景。](skills/commercial-poster-workgroup/assets/training-collar-v5/posters/03-room.jpg)](skills/commercial-poster-workgroup/assets/training-collar-v5/posters/03-room.jpg) | [![训狗器海报：边牧跃过水花，接收器在前景，标题为 A SPLASH IS NOT A STOP SIGN。](skills/commercial-poster-workgroup/assets/training-collar-v5/posters/04-splash.jpg)](skills/commercial-poster-workgroup/assets/training-collar-v5/posters/04-splash.jpg) |

[训狗器视觉拆解](skills/commercial-poster-workgroup/references/aurasunny-collar-v5-case.md)说明这四张图的构图机制、产品核对边界和迁移方法。另有[Aurasunny Jungle 五件套案例](skills/commercial-poster-workgroup/references/aurasunny-jungle-case.md)，记录英国、澳大利亚和新西兰的本地场景、组套权益与已核验价格。[图片使用边界](ASSETS.md)适用于两组素材。

## 核心 Skill 执行决策链

这是一条**可复现、可审查的工作决策链**。它记录输入、判断和交付标准，不依赖复用案例产品或固定画风。

```mermaid
flowchart LR
    A[产品资料<br/>目标市场与版位] --> B[事实与证据清单<br/>外观、功能、价格、限制]
    B --> C[受众时刻<br/>具体痛点与情绪]
    C --> D[一句传播命题<br/>看完应理解什么]
    D --> E[概念卡<br/>夸张事件、产品因果、文案转折]
    E --> F[整体版式<br/>焦点、字级、色彩、留白]
    F --> G[参考真实产品<br/>图文一次生成]
    G --> H{成品检查}
    H -- 通过 --> I[交付海报<br/>记录市场、权益与验证时间]
    H -- 概念或阅读路径不清 --> E
    H -- 产品、文字或权益有误 --> F
```

关键判断按顺序进行：

1. **能说什么？** 区分可见产品事实、商家主张、市场情境证据和创意假设；价格、币种、套装数量与产品图必须对应。
2. **谁会在什么时刻在意？** 每张图选择一个具体的用户情境，只设定一个希望观众立即读懂的结论。
3. **画面为何成立？** 用一个夸张但易懂的事件制造视觉钩子；产品必须推动或解释这个事件，标题与图像共同完成意义转折。
4. **第一眼看到哪里？** 先确定主体动作和阅读路径，再安排标题断行、字号反差、辅助句、权益信息、色彩和留白；在同一次生成中完成图文版式。
5. **能否直接投放？** 按全图、手机缩略图、产品局部和逐字文案检查。若 SKU 外观、组件数量、价格或关键字有误，修正方案并重新生成整张图。

四张预览分别使用破裂文字、双主体关系、文字投影和水花截面来组织视线；它们共享这条决策链，而非共用同一个构图模板。

## 快速开始

克隆仓库并安装工作组入口：

```bash
git clone https://github.com/Alex647648/commercial-poster-workgroup-skills.git
cp -R commercial-poster-workgroup-skills/skills/commercial-poster-workgroup ~/.codex/skills/
```

在 Codex 新会话中输入：

```text
使用 $commercial-poster-workgroup 分析这个产品及目标市场，按真实产品图与已核验价格，生成 4 张带文案的 Facebook 海报：<产品链接>
```

若希望先审概念，将“生成 4 张”改为“先给我概念与设计方案”。若需全部专项方法，可运行 `cp -R commercial-poster-workgroup-skills/skills/* ~/.codex/skills/`。

## 工作组

| Skill | 职责 |
| --- | --- |
| [`commercial-poster-workgroup`](skills/commercial-poster-workgroup/SKILL.md) | 主入口：证据、创意、版式、生成、质检与交付 |
| [`product-ad-strategy`](skills/product-ad-strategy/SKILL.md) | 产品事实、用户情境、卖点和证据链 |
| [`audience-conversion-copy`](skills/audience-conversion-copy/SKILL.md) | 受众细分、语言结构、转化文案 |
| [`visual-metaphor-ads`](skills/visual-metaphor-ads/SKILL.md) | 单帧戏剧、视觉隐喻与文字转折 |
| [`product-locked-visual-ads`](skills/product-locked-visual-ads/SKILL.md) | 产品外观和组件准确性、一次性文字入画 |
| [`visual-reference-to-skill`](skills/visual-reference-to-skill/SKILL.md) | 将参考图解析成可迁移的视觉传达语法 |
| [`gc-commercial-visual-translation`](skills/gc-commercial-visual-translation/SKILL.md) | 41 种 GC 实验风格的商用转译；风格描述已随本 skill 打包 |

主入口可单独使用；其他六个 skill 提供深入的专项指导。每个 skill 都有独立的 `SKILL.md`，所需参考资料位于该 skill 的 `references/`。完整目录清单见 [`manifest.json`](manifest.json)。

## 案例与来源

[`Aurasunny 训狗器 V5 案例`](skills/commercial-poster-workgroup/references/aurasunny-collar-v5-case.md)提供首页四张视觉参考，重点是戏剧性、主视觉与文字的一体构图。[`Aurasunny Jungle 案例`](skills/commercial-poster-workgroup/references/aurasunny-jungle-case.md)保存了英国、澳大利亚、新西兰四个 Facebook 广告方向、四张海报、产品参考图和[站外投放文案](skills/commercial-poster-workgroup/references/aurasunny-jungle-launch-copy.md)，重点是市场情境、套装权益和产品身份核验。Jungle 案例价格是 **2026-12-10** 的记录，不能当成实时价格。

案例参考图中的品牌、包装与产品照片属于相应权利人；生成的案例海报也仅作流程展示。图像文件的使用边界见 [`ASSETS.md`](ASSETS.md)。不要把案例图中的产品替换成其他 SKU 后直接投放。

本仓库从 [GC Aesthetic Style Skills](https://github.com/Alex647648/gc-aesthetic-style-skills) 中拆分工作流程部分，原有的 41 个实验风格 skill 未在此重复收录。

## License

Skill 指令、参考说明和维护脚本采用 [MIT License](LICENSE)。案例图片不包含在 MIT 授权范围内，见 [`ASSETS.md`](ASSETS.md)。
