# UI 自动化框架进阶计划

> 目标：在保留当前 Selenium + pytest + Page Object 设计的基础上，逐步把 `UI/web` 从学习阶段的最小可用骨架，完善成稳定、可维护、可扩展的项目测试框架。本文重点是改进自己的框架，不是复制 SeleniumBase。

## 一、当前框架概况

当前主要结构：

```text
UI/web/
├── base/page_base.py       # BasePage：基础查找、点击、输入、截图等
├── common/tools.py         # DriverUtil、GetLog 和数据读取工具
├── config/config.py        # URL、路径、浏览器、超时配置
├── pages/                  # LoginPage、InventoryPage、ProductPage
├── testcases/              # pytest 测试用例
├── docs/test-cases.md      # 测试范围和用例清单
└── pytest.ini              # pytest 收集和运行配置
```

目前已经具备基本分层：**页面类负责页面行为，测试用例组织流程并断言，BasePage 提供可复用操作**。这条 Page Object 主线应当保留。

## 二、目标结构（逐步演进，不要求一次完成）

```text
UI/web/
├── conftest.py              # pytest fixture、driver 生命周期、失败产物
├── framework/
│   ├── driver_factory.py    # 只创建和配置浏览器
│   ├── base_page.py        # 通用页面操作与等待
│   └── artifacts.py        # 截图、URL、页面源码等失败产物
├── pages/                   # 页面对象
├── components/              # 可复用页面组件（有真实需求后再建）
├── workflows/               # 跨页面业务流程（流程变复杂后再建）
├── testcases/               # 测试场景与断言
├── data/                    # 测试数据
├── config/                  # 环境及运行配置
├── reports/                 # 报告运行产物，不纳入版本控制
└── docs/
```

当前不用急着创建所有目录。先完成浏览器生命周期、等待与失败现场收集，再按实际复杂度决定是否拆出 `framework/`、`components/` 或 `workflows/`。

## 三、分阶段实施清单

### 阶段 0：整理现状，建立可信的基线

- [ ] 确认 `UI/web/testcases/test_login.py` 的目标网站和账号。它目前使用的账号及中文错误提示与 SauceDemo 配置不一致；确认后决定修正、迁移还是单独标记，避免混入 SauceDemo 回归集。
- [ ] 修复 `LoginPage.get_success_result()` 引用已注释掉的 `success_text` 定位器的问题；成功登录优先验证 URL 和登录后页面的可见状态。
- [ ] 统一页面导航职责。`DriverUtil.get_driver()` 当前会打开 `BASE_URL`，而 `LoginPage.open_page()` 也会打开登录页；确定由测试/页面负责导航，driver 工厂只负责创建浏览器。
- [ ] 检查并脱敏日志。`BasePage.input_text()` 会记录输入值，密码等敏感内容不能明文写入日志。
- [ ] 区分源码和运行产物：日志、截图、报告、pytest 缓存和 `__pycache__` 应按项目约定忽略，不提交。

**完成标准：** SauceDemo 测试目标明确；相关登录用例可独立运行；上述定位器、重复导航和敏感日志问题已处理。

### 阶段 1：用 pytest fixture 统一浏览器生命周期

- [ ] 在 `UI/web/conftest.py` 中建立 function-scoped `driver` fixture。
- [ ] fixture 负责创建 driver，并用 `yield` / `finally` 确保测试成功或失败后都关闭浏览器。
- [ ] 测试类通过 fixture 获取 driver，不再重复实现 `setup_method()` 和 `teardown_method()`。
- [ ] 把浏览器创建抽到 `DriverFactory`（可以先继续放在 `common/tools.py`，稳定后再移动）。它只创建和配置 driver，不负责打开某个业务页面。
- [ ] 先保持每条测试用例独立的新浏览器会话；不要过早复用会话或并行运行。

**完成标准：** 所有测试都通过同一处创建/清理浏览器；单条用例失败后浏览器仍能可靠关闭。

### 阶段 2：完善 BasePage 的等待和交互语义

- [ ] 保留显式等待，避免用固定 `sleep` 作为同步方案。
- [ ] 明确区分等待元素存在、可见、可点击，以及等待 URL/页面状态变化的方法。
- [ ] 点击时等待可交互状态；输入时等待元素可见或可用，并继续先清空再输入。
- [ ] 减少宽泛异常捕获和重复日志；发生异常时使用裸 `raise` 保留原始 traceback，不要把密码等输入值写入日志。
- [ ] 由页面对象表达页面级行为；测试用例保留业务断言。

**建议的职责：**

```text
BasePage：wait_visible / wait_clickable / click / input_text / get_text
具体 Page：定位器、页面状态等待、页面业务操作
TestCase：业务流程编排、结果断言
```

**完成标准：** 页面操作使用一致的等待策略；失败信息能指出具体操作和定位器；日志不包含敏感输入。

### 阶段 3：统一失败现场收集

- [ ] 测试失败时自动保存截图。
- [ ] 同时保存当前 URL、页面标题；需要时保存页面源码和浏览器日志。
- [ ] 产物按测试节点 ID 命名，避免不同用例互相覆盖。
- [ ] 将 `reports/`、截图、日志等运行产物加入忽略规则，并确认不会误提交。
- [ ] 对页面源码、日志等可能包含个人信息或 token 的数据设置保留和清理规则。

**完成标准：** 任意测试失败都能自动找到对应截图和基础上下文，不需要每个测试手写 `try/except`。

### 阶段 4：保持并增强 Page Object

- [ ] 页面类只封装本页面的定位器和操作，不把跨多个页面的完整测试流程塞进 `BasePage`。
- [ ] 统一页面类命名和方法命名，例如 `LoginPage`、`InventoryPage`、`ProductPage`。
- [ ] 页面跳转方法可以在需要时返回目标页面对象，例如 `open_product()` 返回 `ProductPage`；先保证测试易读，不为模式而模式。
- [ ] 多个页面重复出现的导航栏、侧边栏、购物车角标等，确实复用后再抽成 `components/`。
- [ ] 跨页面流程复杂或多处复用时再抽 `workflows/`；简单流程留在测试用例里即可。
- [ ] 测试断言尽量验证用户可观察结果（URL、文案、元素、价格或数量），不要只验证方法没有报错。

**完成标准：** 页面对象、共享组件、测试断言边界清楚；页面改动尽量只需修改对应对象。

### 阶段 5：配置与测试数据

- [ ] 将浏览器类型、headless、基础 URL、超时等设置集中管理。
- [ ] 按需支持命令行参数或环境变量覆盖配置，例如浏览器和运行环境。
- [ ] 测试账号与业务数据从测试数据/环境配置读取，不散落在测试代码中。
- [ ] 账号密码、访问令牌等真实敏感信息通过环境变量或安全的 CI secret 提供，不写入仓库。
- [ ] 先只支持本地和一个测试环境；确有需求再扩展多环境配置、远程 Grid 等能力。

**完成标准：** 切换浏览器或测试环境时不需要修改页面对象和测试逻辑；敏感信息不进入代码仓库和普通日志。

### 阶段 6：报告、标记和 CI

- [ ] 用 pytest marker 区分 smoke、回归、慢速或依赖外部服务的用例。
- [ ] 固定一组稳定、较短的 P0 冒烟用例，作为本地和 CI 的快速验证集。
- [ ] 配置 CI 执行代码检查和选定的 headless 冒烟测试。
- [ ] 选择并接入一种报告方案（例如 Allure 或 pytest HTML），同时明确报告产物保存位置。
- [ ] 测试稳定且相互隔离后，再评估并行执行；不要在共享账号、共享状态未隔离时直接加并发。

**完成标准：** CI 能重复运行一组稳定用例；失败时有报告和截图可定位；本地与 CI 使用同一套配置入口。

## 四、学习 SeleniumBase 时重点看什么

SeleniumBase 是参考实现，不是必须整体迁移的目标。按当前框架的改进顺序学习：

1. [BaseCase 基本用法](../UI/SeleniumBase/help_docs/syntax_formats.md#L42-L67)：测试生命周期及页面操作 API。
2. [Page Object 示例](../UI/SeleniumBase/help_docs/syntax_formats.md#L153-L203)：观察 SeleniumBase API 如何与页面对象配合；保留自己更适合的 `BasePage(driver)` 注入方式，不必照抄每个方法都传 `self` / `sb`。
3. [页面动作实现](../UI/SeleniumBase/seleniumbase/fixtures/page_actions.py)：参考等待、点击和输入操作的实现方式。
4. [浏览器启动](../UI/SeleniumBase/seleniumbase/core/browser_launcher.py)：需要增强浏览器配置时再看。
5. [pytest 插件](../UI/SeleniumBase/seleniumbase/plugins/pytest_plugin.py)：需要理解参数、fixture 和运行生命周期时再看。

暂时不需要把 UC、CDP、MCP、Recorder、Dashboard 等能力加入自己的框架，除非项目出现明确需求。

## 五、近期优先级

建议按下面顺序推进，完成一项并验证后再开始下一项：

1. **P0：整理现有登录测试、修复 `success_text`、统一页面导航、密码日志脱敏。**
2. **P1：将 driver 创建和关闭迁移到 pytest fixture。**
3. **P1：完善 BasePage 等待方法和失败错误信息。**
4. **P1：增加失败自动截图及 URL/标题等现场信息。**
5. **P2：整理测试数据与环境配置。**
6. **P2：接入稳定的 smoke 测试、报告和 CI。**
7. **按需：组件对象、跨页面 workflows、远程 Grid、并行执行。**

## 六、阶段性原则

- 小步提交和验证，不做一次性大重构。
- 先解决重复、脆弱和难排查的问题，再增加新功能。
- 保留 Page Object；框架层提供通用能力，页面层描述页面，测试层负责场景和断言。
- 每项新能力都要有对应测试或示例，并确认运行产物不会污染版本控制。
- 以当前项目的实际需求决定是否实现，不以“功能数量接近 SeleniumBase”为目标。
