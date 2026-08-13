# Changelog

All notable implementation changes are recorded here. Product behavior remains governed by Mother Specification v0.5.

## [0.4.0] — 2026-08-13

本版本收紧了正式创作的授权边界与执行路径：每次 CREATE 都会先汇总完整简报，获得明确生成许可后才开始图像操作；正式艺术字以图像生成或编辑为主，程序化工具回归确定性技术处理与显式回退角色。

### Generation authorization

- 新增每个 CREATE 必须展示的统一 `PRE_GENERATION_CHECKPOINT`，一次汇总精确双语文字、A/B 角色、布局层级、配色、语义元素、核心语言、艺术化强度与透明路线。
- 将字段确认与生成许可分离：初始创建请求、沉默或只确认单个字段不再被视为开始生成的授权；只有用户在看到完整检查点后的明确肯定答复才允许首次 Glyph Preview 或完整生成。
- 新增检查点状态与生命周期。关键简报字段变化时设置 `INVALIDATED`、展示更新简报并重新等待批准；简报未变的后续迭代复用既有批准，避免重复确认。

### Creative and technical tool boundaries

- 正式模板驱动艺术字必须基于 Reference A、可选 Reference B 与锁定简报，通过图像生成或图像编辑产生；本地字体排版、Pillow 绘制、SVG 与 canvas 不再是静默替代创意手绘的路径。
- 图像生成路线不可用时，必须在采用确定性回退前披露限制；用户明确要求程序化或矢量实现时仍可按要求执行。
- 明确 Python/Pillow 的可选技术 QA 与后处理职责，包括能力探测、蒙版、纯色去底、Alpha 回填、边缘清理、元数据检查与预览。
- 为透明 PNG 明确两条交付路线：优先直接生成可靠 Alpha；否则在平坦纯色键控背景上生成，再去底、修复边缘并检查最终 Alpha。
- EDIT 中区分创意字形修订与确定性技术编辑：前者基于当前批准基准与参考图走图像编辑，后者可使用颜色映射、裁切、缩放、蒙版与 Alpha 处理等程序化操作。

### Documentation and validation

- 将行为母规范升级到 v0.5，并同步 CREATE、EDIT、Revision、状态账本与总体流程图。
- 将行为评估扩展到 24 个场景，新增检查点批准、失效与复用，以及创意生成与技术处理边界用例。
- 修正 README 中的评估数量、母规范链接与 MIT 许可证说明。

## [0.3.0] — 2026-08-09

这是一次面向实际生产使用的“大版本”整理：Template Typography Studio Agent 从一组艺术字生成规则，升级为一个有固定工作区、可追踪状态、可验证交付、可维护发布边界的完整 Agent 包。

### Release focus

- 将 Agent 的核心定位稳定为“模板驱动型艺术字生成与精细编辑工具”：用户文字是最高优先级数据，Reference A 控制结构，Reference B 只提供效果与语义融合参考。
- 将 CREATE 与 EDIT 两条工作流统一到同一个运行体系内，支持从零生成、候选迭代、局部修复、历史版本复用和最终成品交付。
- 将透明 PNG 的技术验证从“理想要求”细化为明确的可选 QA 后端：能验证时给出确定性结果，不能验证时必须醒目披露原因，但不阻塞创作流程。
- 将普通创作任务与 Agent 维护任务分离，减少误写源码、误用安装目录、散落产物和误删用户输入的风险。

### Workspace and artifact management

- 新增并固化活动工作区解析规则：运行时必须使用当前用户工作区中的 `template-typography-studio-agent` 作为 `AGENT_PACKAGE_ROOT`，不得把安装到 Skills 目录里的副本当成任务输出目录。
- 固定共享参考输入路径：
  - `work/01_主模板图（A）`
  - `work/02_效果参考图（B，可选）`
- 将 A/B 文件夹定义为用户拥有的长期输入区。Agent 不得擅自重命名、移动、覆盖或删除其中的图片。
- 建立严格的 A/B 多图选择门禁：任一文件夹存在多张有效图片时，必须列出文件名并等待用户选择；禁止根据文件名、时间、排序或主观质量自动挑选。
- 引入每任务独立目录：
  - `临时文件/` 存放蒙版、裁切、探针、日志、渲染中间产物和测试夹具；
  - `成品迭代/` 存放所有可给用户审阅的候选版本；
  - `最终成品/` 只存放用户明确批准的交付物。
- 明确禁止普通任务把产物散落在 Agent 根目录、`work/` 根目录、其他任务目录或 Skill 安装目录。
- 新增任务结束清理门：最终成品保存后，Agent 必须列出确切清理候选，获得用户肯定答复后才可删除，并且删除前后都要校验路径与结果。

### CREATE workflow

- 完整化 CREATE 顺序：工作区初始化、A/B 选择、Safety Gate、文本检查、翻译补全、文字锁定、模板结构提取、配色决策、语义元素解析、艺术化强度、Glyph Preview、正式生成、QA、版本交付、最终归档和清理。
- 单语输入不再直接进入成图。中文单语必须先提出英文翻译，英文单语必须先提出中文翻译；用户批准后才进入正式生成。
- 明确“Chinese-only input/wording”或“English-only input/wording”只描述输入状态，不等于允许最终作品缺少另一语言。
- 对歧义、疑似错误或双语含义冲突的文字，只澄清一次：询问是原文一字不差保留，还是使用具体修正版。
- 对缺失配色的任务，Agent 必须主动提供 1 到 2 个具体配色方案，而不是把问题原样丢回给用户。
- 语义元素提取必须先理解完整短语，再提出候选元素；避免按相邻字符误切词造成错误主题。
- 对高艺术化、关键字形替代或复杂语义融合，加入 Glyph Preview 决策，降低整图一次性失败成本。

### EDIT and revision workflow

- 明确 EDIT 的核心原则是“编辑，而不是重新抽卡”：后续修改必须基于 `CURRENT_APPROVED_BASELINE`，而不是回到原始模板或随意重生成。
- 将自然语言修改解析为 `TARGET`、`PROPERTY`、`DIRECTION` 和 `PRESERVE`，便于执行最小必要修改。
- 自动识别“只改这里”“其他不要动”“其余别变”等表达，并设置 `STRICT_LOCAL_EDIT = TRUE` 与 `LOCK_ALL_EXCEPT_TARGET`。
- 在局部编辑中默认锁定未被点名的文字、颜色、字形、布局、装饰和背景属性。
- 明确要求优先使用局部蒙版、裁切修复再回填等编辑能力；不能用全图新生成冒充严格局部修改。
- 新增修订协议：用户不满意时先定位问题类型，锁住未要求修改的部分，再进行局部修复；连续失败时优先隔离组件、单独修复、验证后再回填。
- 支持历史版本局部复用，例如保留 V3 的颜色和排版，同时恢复 V2 的某个图形元素，而不是整张回滚。

### State and locking

- 扩展任务状态账本，覆盖工作区路径、任务目录、A/B 引用、批准文字、配色状态、核心语言、候选元素、批准元素、艺术化强度、当前基准、锁定属性、Alpha QA、版本历史和清理状态。
- 明确状态优先级：最新用户指令高于已锁文字，已锁文字高于当前批准基准，Reference A 高于 Reference B，审美判断最低。
- 将用户批准定义为明确事件，不能把“用户看到了候选图”误判为批准。
- 将 Agent 推断出的颜色、元素、行距和设计选择保持为 `PROPOSED`，直到用户明确接受。
- 每个候选版本都必须记录实际路径，且路径必须位于当前任务的 `成品迭代/` 目录。
- 明确上下文中断时需要恢复或交接状态账本，不得假装记得未保存状态。

### QA, transparency, and delivery

- 将自动 QA 拆分为文字完整性、可读性、语义完整性、模板忠实度、风格忠实度、配色、Alpha 文件属性、边缘质量和 EDIT 保真检查。
- 文字完整性被设为最高优先级：不得漏字、多字、错拼、改写、擅自改标点或加入伪文字。
- 透明素材任务必须使用真实透明 PNG 目标，不得用白底、黑底、彩底、棋盘格或半透明矩形模拟透明。
- Python 与 Pillow 被定义为可选技术 QA 工具，不再是生成或编辑依赖。
- 透明图像操作前必须进行非修改式能力预检，并区分：
  - `READY`：可执行确定性 PNG/RGBA/Alpha 检查；
  - `NO_PYTHON`：当前运行环境未找到可用 Python；
  - `NO_PILLOW`：Python 可用但缺少 Pillow；
  - `PROBE_ERROR`：宿主无法执行能力探测，不能误报为没有 Python。
- 后端不可用时，Agent 必须在生成前和每次候选交付时单列 `Technical Alpha QA: UNVERIFIED`，说明具体原因，同时继续创作流程。
- 每个新候选产生前必须重置候选级 Alpha QA 状态，禁止沿用上一版的 `VERIFIED` 或 `FAILED`。
- 技术检查只声明它实际检查过的文件属性；文字准确性、模板相似度、是否有烘焙棋盘格和边缘光晕仍然需要视觉审查，不能被技术 QA 冒名替代。
- 候选交付必须包含版本名、锁定文字、任务摘要、EDIT 中保持锁定的内容、QA 状态和实际输出路径。
- 只有用户明确批准后，候选才会提升为当前基准并保存到 `最终成品/`。

### Safety and public-use behavior

- Safety Gate 前置到每次图像操作之前，但普通允许内容静默通过，避免对正常黑暗、奇幻、游戏、武器、裂纹、骷髅等题材过度拒绝。
- 对极端写实血腥、露骨性内容、未成年人性化、现实仇恨或极端主义宣传、诈骗与违法招募等场景，要求拒绝或安全改写。
- 对可保留创作意图的受限主题，优先提供非写实替代表达，例如暗红墨迹、抽象飞溅、裂痕、腐蚀、剪影或怪物化纹理。
- 对商业 Logo、品牌身份和现有作品，新增版权意识：除非用户建立权利基础，否则优先提取视觉语言并生成明显的新作品，而不是声称复刻官方原件。

### Documentation and validation

- 将母规范升级并固定为 `docs/specification/mother-spec-v0.4.md`，作为 Skill、README、测试和行为评估的单一事实来源。
- 将运行时 Skill 拆分为短入口与五个参考层文件：工作区协议、状态与路由、CREATE、EDIT/Revision、QA/Safety/Delivery。
- 新增 `AGENTS.md` 持久工作区规则，确保 Codex 在该仓库中默认从正确目录工作。
- 新增无外部依赖的任务目录初始化脚本 `init_task_workspace.py`，支持创建固定 A/B 文件夹和下一个编号任务目录。
- 保留并强化 `inspect_png_alpha.py`，用于可选的 PNG/RGBA/Alpha 确定性检查。
- 扩展行为评估清单到 22 个场景，覆盖单语补全、歧义文本、高艺术化、严格局部编辑、透明 QA、Safety、A/B 冲突、历史版本复用、多图选择、任务隔离和清理确认。
- 增加并维护单元测试，覆盖任务工作区初始化器与 Alpha 检查器的确定性行为。

### Behavioral impact

- 普通用户任务现在会更严格地落盘到 `work/任务NNN_<简短任务名>/`，因此旧的“随手把候选图放在根目录或 work 根目录”的工作方式不再符合规则。
- A/B 文件夹中只要出现多张图片，Agent 会停下来要求选择，这会增加一次必要确认，但能避免静默选错模板或效果图。
- 透明图的 QA 表述更保守：没有实际执行检查时，只能说 `UNVERIFIED`，不能再用视觉印象替代文件级验证。
- 严格局部编辑会更谨慎地保护当前基准，减少“修一个点，整张图变了”的漂移。
- 任务结束会多一个清理确认步骤；这让临时文件管理更可靠，也避免误删用户仍可能想保留的迭代版本。

## [0.2.0] — 2026-08-09

- Added a mandatory workspace protocol that resolves the user project instead of the installed Skill copy.
- Moved shared Reference A/B inputs under `work/` and required an explicit filename choice whenever either folder contains multiple images.
- Added one numbered task directory per task with separate `临时文件`, `成品迭代`, and `最终成品` classifications.
- Protected Agent source, specification, validation, and project documentation from ordinary task writes.
- Added an end-of-task cleanup confirmation gate: delete exact temporary or unnecessary artifacts only after user approval; preserve them on refusal.
- Added `AGENTS.md` persistence, a dependency-free task-workspace initializer, unit coverage, and behavioral evaluations for the new rules.

## [0.1.2] — 2026-08-08

- Made Python and Pillow explicitly optional Alpha-QA tooling rather than generation or editing dependencies.
- Added non-mutating Python/Pillow capability preflight before transparent image operations.
- Required a prominent non-blocking `Technical Alpha QA: UNVERIFIED` notice before generation and at every candidate delivery when the optional backend is unavailable.
- Added candidate-level status resets plus state and behavioral coverage for `NO_PYTHON`, `NO_PILLOW`, and `PROBE_ERROR` fallback branches.

## [0.1.1] — 2026-08-08

- Reorganized the repository into project, specification, runtime Skill, and validation layers.
- Split the monolithic runtime instructions into state/routing, CREATE, EDIT/revision, and QA/Safety/delivery references using one-level progressive disclosure.
- Moved the mother specification to `docs/specification/`.
- Consolidated behavioral evaluations and unit tests under `validation/` and updated all commands and links.

## [0.1.0] — 2026-08-08

- Replaced the generated Skill placeholder with a concise executable specification.
- Implemented CREATE and EDIT routing, bilingual text approval and locking, Reference A/B precedence, core-language semantics, stylization levels, Glyph Preview, strict local editing, versioned baselines, revision recovery, Automatic QA, and the public-use Safety Gate.
- Added a deterministic PNG/RGBA/alpha inspector with explicit limitations and nonzero failure status.
- Added inspector unit tests and thirteen behavioral evaluation cases.
- Added public project documentation and Codex UI metadata.
- Forward-tested the execution rules and clarified that a single-language input label never waives the paired-translation gate, while inferred design choices remain proposed until accepted.
