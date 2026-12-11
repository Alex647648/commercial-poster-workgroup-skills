# Commercial Poster Workgroup Skills

一套可独立安装的 Codex skills，用于把产品资料、市场痛点和视觉参考转成有戏剧性、产品准确、文字与画面一体设计的商用海报。

**7 个 skill｜完整案例参考｜可直接调用**

## 海报预览

同一款五件套狗玩具，分别针对英国雨天、澳大利亚炎热天气、新西兰玩具轮换和英国玩耍后的陪伴场景。点击图片查看原图；这是方法演示，画面中的价格为 **2026-12-10** 的案例记录，投放前须重新核验。

| 英国：雨天，室内仍有冒险 | 澳大利亚：炎热天气，室内换个玩法 |
| --- | --- |
| [![英国雨天海报：狗叼着老虎玩具跃入室内，标题为 THE WALK GOT RAINED OFF. THE JUNGLE DIDN’T.](skills/commercial-poster-workgroup/assets/jungle-case/posters/01_uk_rain_set_39-95.png)](skills/commercial-poster-workgroup/assets/jungle-case/posters/01_uk_rain_set_39-95.png) | [![澳大利亚炎热天气海报：热路面与室内玩耍形成对照，标题为 HOT PAVEMENT? PLAY IT COOL.](skills/commercial-poster-workgroup/assets/jungle-case/posters/02_au_heat_set_77-95.png)](skills/commercial-poster-workgroup/assets/jungle-case/posters/02_au_heat_set_77-95.png) |
| 新西兰：五只玩具组成角色阵容 | 英国：从玩耍转入依偎 |
| [![新西兰五件套海报：五只动物玩具像剧团登场，标题为 SAME OLD TOY? MEET THE WHOLE CAST.](skills/commercial-poster-workgroup/assets/jungle-case/posters/03_nz_five_cast_set_95-95.png)](skills/commercial-poster-workgroup/assets/jungle-case/posters/03_nz_five_cast_set_95-95.png) | [![英国陪伴场景海报：狐狸玩具连接玩耍与休息，标题为 FROM SQUEAK TO SNOOZE.](skills/commercial-poster-workgroup/assets/jungle-case/posters/04_uk_cuddle_set_39-95.png)](skills/commercial-poster-workgroup/assets/jungle-case/posters/04_uk_cuddle_set_39-95.png) |

完整概念、文案、产品参考图及使用边界见[案例说明](skills/commercial-poster-workgroup/references/aurasunny-jungle-case.md)与[图片授权说明](ASSETS.md)。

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

四张预览分别检验四个不同的受众假设；它们共享这条决策链，而非共用同一个构图模板。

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

[`Aurasunny Jungle 案例`](skills/commercial-poster-workgroup/references/aurasunny-jungle-case.md)保存了英国、澳大利亚、新西兰四个 Facebook 广告方向，以及四张已认可海报、对应的产品参考图和[站外投放文案](skills/commercial-poster-workgroup/references/aurasunny-jungle-launch-copy.md)。这些文件用于学习构图、视觉叙事、文字层级和产品一致性。案例价格是 **2026-12-10** 的记录，不能当成实时价格。

案例参考图中的品牌、包装与产品照片属于相应权利人；生成的案例海报也仅作流程展示。图像文件的使用边界见 [`ASSETS.md`](ASSETS.md)。不要把案例图中的产品替换成其他 SKU 后直接投放。

本仓库从 [GC Aesthetic Style Skills](https://github.com/Alex647648/gc-aesthetic-style-skills) 中拆分工作流程部分，原有的 41 个实验风格 skill 未在此重复收录。

## License

Skill 指令、参考说明和维护脚本采用 [MIT License](LICENSE)。案例图片不包含在 MIT 授权范围内，见 [`ASSETS.md`](ASSETS.md)。
