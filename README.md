# Commercial Poster Workgroup Skills

一套可独立安装的 Codex skills，用于把产品资料、市场痛点和视觉参考转成有戏剧性、产品准确、文字与画面一体设计的商用海报。

**7 个 skill｜完整案例参考｜可直接调用**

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

## 方法

1. **核对事实。** 从产品页或授权图片确认 SKU、外观、组件、功能与市场价格；区分可见事实、卖家说法、第三方情境证据和创意假设。
2. **定义传播目标。** 每张海报只解决一个用户情境，并明确观看后的第一层理解。
3. **设计单帧事件。** 让画面发生一个夸张而可读的动作，让产品成为事件的因果枢纽；标题与图像共同完成意义转折。
4. **一次性完成版式。** 在生成时同时设计图像和准确文案，明确主次字号、断行、色彩、留白和手机尺寸的阅读路径。
5. **锁定产品与权益。** 对照真实图片审查形状、颜色、数量和细节；价格、币种与套装单位按目标市场重新核验。
6. **复核成品。** 检查全图、手机缩略图、产品特写和逐字文案，淘汰画面好看但产品或信息错误的版本。

这套流程可复现的是**决策方法与质量门槛**；生成式图像的像素结果会随模型和参考素材变化。

## 案例与来源

[`Aurasunny Jungle 案例`](skills/commercial-poster-workgroup/references/aurasunny-jungle-case.md)保存了英国、澳大利亚、新西兰四个 Facebook 广告方向，以及四张已认可海报、对应的产品参考图和[站外投放文案](skills/commercial-poster-workgroup/references/aurasunny-jungle-launch-copy.md)。这些文件用于学习构图、视觉叙事、文字层级和产品一致性。案例价格是 **2026-12-10** 的记录，不能当成实时价格。

案例参考图中的品牌、包装与产品照片属于相应权利人；生成的案例海报也仅作流程展示。图像文件的使用边界见 [`ASSETS.md`](ASSETS.md)。不要把案例图中的产品替换成其他 SKU 后直接投放。

本仓库从 [GC Aesthetic Style Skills](https://github.com/Alex647648/gc-aesthetic-style-skills) 中拆分工作流程部分，原有的 41 个实验风格 skill 未在此重复收录。

## License

Skill 指令、参考说明和维护脚本采用 [MIT License](LICENSE)。案例图片不包含在 MIT 授权范围内，见 [`ASSETS.md`](ASSETS.md)。
