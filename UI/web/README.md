# UI 自动化测试框架说明

本目录是基于 **Selenium + pytest + Page Object** 的 Web UI 自动化测试项目，目前包含 SauceDemo 测试。后续加入 Automation Exercise 等目标时，页面对象和用例按站点分目录，框架能力继续共享。

框架的基本职责边界如下：

```text
framework：提供可复用的自动化基础能力
pages：描述具体页面的元素和页面操作
workflows：组织跨页面、可复用的业务流程（有需要时再创建）
testcases：编排测试场景并进行业务断言
config：集中管理运行配置
docs：维护测试范围和用例说明
```

页面对象负责“如何操作页面”，测试用例负责“验证什么结果”。不要把具体业务断言或完整测试流程堆到 `framework` 中。

## 一、当前目录结构

```text
UI/web/
├── framework/       # UI 自动化框架核心能力
├── pages/           # 按目标站点组织的页面对象
│   └── saucedemo/
├── common/          # 通用工具
├── config/          # 通用配置及各目标站点配置
│   ├── config.py
│   ├── saucedemo.py
│   └── automation_exercise.py
├── testcases/       # 按目标站点组织的 pytest 用例
│   └── saucedemo/
├── docs/            # 测试文档
├── logs/            # 运行日志，不属于源码
├── reports/         # 测试报告、截图等运行产物
├── pytest.ini       # pytest 配置
└── README.md        # 当前目录说明
```

新站点的用例开始实现时，在 `pages/` 和 `testcases/` 下分别增加对应站点目录；通用能力仍放在 `framework/` 或 `common/`，不要复制一套框架。

以下目录或文件可能由 Python、pytest 或测试运行过程自动生成：

- `__pycache__/`：Python 字节码缓存，不应手工修改或提交。
- `.pytest_cache/`：pytest 缓存目录，不应作为源码使用。
- `logs/`：运行日志目录。
- `reports/`：报告、截图、页面源码等测试产物目录。

## 二、各子文件夹的作用

### 1. `framework/`：框架核心层

存放与具体业务页面无关、可以被多个页面和测试复用的基础能力。

当前文件：

| 文件 | 作用 |
|---|---|
| `driver_factory.py` | 创建和配置 Selenium WebDriver，支持 Chrome、Firefox 和 Edge；只负责浏览器，不负责打开业务页面。 |
| `base_page.py` | 所有页面对象的基类，提供元素查找、点击、输入、获取文本、窗口切换、iframe 切换和截图等通用操作。 |
| `artifacts.py` | 预留给失败现场收集能力，后续可统一保存截图、URL、页面标题、页面源码等信息。 |

`framework/` 不应放置以下内容：

- SauceDemo 的用户名、密码或页面定位器；
- 某个具体页面的业务流程；
- 某条测试用例的断言；
- 只使用一次的测试辅助代码。

### 2. `pages/`：页面对象层

每个页面通常对应一个页面类，负责维护该页面的定位器和页面级操作。

当前页面对象：

| 文件 | 页面职责 |
|---|---|
| `saucedemo/login_page.py` | SauceDemo 登录页定位器、打开登录页、输入账号密码、点击登录、读取登录错误提示。 |
| `saucedemo/inventory_page.py` | SauceDemo 商品列表页加载、读取商品信息、打开商品详情。 |
| `saucedemo/product_detail_page.py` | SauceDemo 商品详情页加载、读取商品详情、返回商品列表。 |

页面对象可以调用 `framework.base_page.BasePage` 提供的通用方法，但不应承担测试断言。例如，`InventoryPage` 可以返回商品列表，商品数量是否为 6 应由测试用例断言。

### 3. `common/`：通用工具层

存放尚未归入具体框架模块、但会被多个模块复用的通用工具。

当前 [tools.py](common/tools.py) 包含：

- `GetLog`：创建和复用项目日志器；
- `read_json_data()`：读取 `data/` 目录中的 JSON 测试数据。

浏览器创建逻辑已经迁移到 `framework/driver_factory.py`，因此 `common/tools.py` 不再负责创建或关闭浏览器。后续如果工具数量增加，可以继续按职责拆分为日志工具、数据读取工具等，避免形成新的“大杂烩”文件。

### 4. `config/`：配置层

集中管理框架通用配置，并将每个目标站点的地址配置分开维护，避免不同网站共用或覆盖同一个 `BASE_URL`。

当前配置：

| 文件 | 作用 |
|---|---|
| [config.py](config/config.py) | 项目路径、日志/报告目录、默认浏览器、ChromeDriver 路径和元素等待时间。 |
| [saucedemo.py](config/saucedemo.py) | SauceDemo 的 `BASE_URL`。 |
| [automation_exercise.py](config/automation_exercise.py) | Automation Exercise 的 Web `BASE_URL` 和 API `API_BASE_URL`。 |

账号密码等敏感信息不应写入配置文件。

### 5. `testcases/`：测试用例层

存放 pytest 测试类和测试方法，负责：

1. 准备测试前置条件；
2. 调用页面对象完成业务操作；
3. 验证 URL、元素、文本、商品数量、价格等用户可观察结果；
4. 清理测试产生的浏览器会话或其他资源。

当前测试文件：

| 文件 | 内容 |
|---|---|
| `saucedemo/test_login_saucedemo.py` | SauceDemo 正常用户登录和锁定用户登录测试。 |
| `saucedemo/test_inventory.py` | SauceDemo 商品列表、商品详情和返回商品列表测试。 |

测试用例不应直接重复实现元素定位细节；页面操作应尽量委托给 `pages/` 中的页面对象。

### 6. `docs/`：测试文档层

存放测试范围、测试数据、用例清单和自动化约定等文档。

当前 [test-cases.md](docs/test-cases.md) 记录了 SauceDemo 登录、商品浏览、购物车、结账和退出登录的测试范围，并为用例定义了 `SD-LOGIN-*`、`SD-INV-*` 等编号。

新增或修改测试用例时，应同步检查文档中的测试范围和用例状态。

### 7. `logs/`：日志运行产物

保存自动化运行过程中产生的日志文件，例如元素定位、页面操作和异常信息。

该目录属于运行产物，不应存放 Python 源码，也不应提交包含账号、密码、token 或个人信息的日志。密码等敏感输入不能明文写入日志。

### 8. `reports/`：测试运行产物

用于保存 pytest 报告、失败截图、页面源码和其他调试现场信息。

后续实现失败现场收集后，建议按测试节点 ID 命名产物，例如：

```text
reports/
└── testcases__saucedemo__test_login_saucedemo__TestSauceDemoLogin__test_login_success/
    ├── screenshot.png
    ├── page.html
    └── context.txt
```

该目录不应纳入版本控制；页面源码和截图可能包含敏感信息，应根据需要清理和限制保留时间。

### 9. `base/`：旧目录，不再使用

原来的 `BasePage` 位于 `base/page_base.py`，目前已经迁移到 `framework/base_page.py`。新的页面对象应从 `framework.base_page` 导入 `BasePage`，不要重新使用 `base/`。

如果目录中只剩 `__pycache__/`，它属于历史运行缓存，可以清理，不代表仍然存在有效的框架源码。

## 三、后续按需创建的目录

这些目录属于目标结构，但当前没有必要为了目录完整而提前创建空目录。

### `conftest.py`：pytest fixture 层

建议放在 `UI/web/conftest.py`，用于统一管理：

- WebDriver 的创建和关闭；
- 测试级别的浏览器生命周期；
- 失败时的截图和其他现场收集；
- 浏览器、环境等 pytest fixture。

完成 fixture 迁移后，测试类可以逐步移除重复的 `setup_method()` 和 `teardown_method()`。

### `data/`：测试数据层

存放可复用的非敏感测试数据，例如 JSON、CSV 或其他数据文件。

适合放入：

- 商品名称；
- 结账测试使用的虚构姓名和邮编；
- 参数化测试数据。

不应放入真实账号密码、访问令牌或其他敏感信息。

### `components/`：页面组件层

当多个页面确实共享同一组界面元素和操作时再创建，例如：

- 顶部导航栏；
- 侧边菜单；
- 购物车图标和商品数量角标。

只有在出现真实重复需求后才抽取组件，不要为了目录结构提前拆分。

### `workflows/`：跨页面业务流程层

当某个跨页面流程被多个测试反复使用，或测试流程明显变复杂时再创建，例如：

- 登录后进入商品列表；
- 添加商品并完成结账；
- 登录、购物、退出的一整套流程。

简单且只使用一次的流程留在测试用例中即可，避免过早增加抽象层。

## 四、运行方式

在 `UI/web` 目录下执行：

```bash
# 收集测试，不启动浏览器
python -m pytest --collect-only -q

# 运行 SauceDemo 登录测试
python -m pytest testcases/saucedemo/test_login_saucedemo.py -q

# 运行 SauceDemo 商品列表和详情测试
python -m pytest testcases/saucedemo/test_inventory.py -q

# 运行全部已收集的测试
python -m pytest -q
```

pytest 的收集规则在 [pytest.ini](pytest.ini) 中定义：测试目录为 `testcases/`，测试文件名匹配 `test_*.py`。

## 五、维护原则

1. `framework` 提供通用能力，不能依赖某个具体业务页面。
2. `pages` 封装页面定位器和页面操作，不负责测试断言。
3. `testcases` 编排场景并验证业务结果。
4. 每条测试用例应尽量独立，并在结束后释放浏览器资源。
5. 优先使用显式等待，不使用固定时间 `sleep` 作为主要同步手段。
6. 运行日志、截图、报告、缓存和 `__pycache__` 不应污染源码提交。
7. 新目录和抽象应由真实复用需求驱动，不以目录数量或功能数量为目标。
