# config/config.py
import os

# 项目根路径
BASE_PATH = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

# Project-wide paths and browser settings are shared across target sites.
# 日志路径
LOG_PATH = os.path.join(BASE_PATH, "logs")
if not os.path.exists(LOG_PATH):
    os.makedirs(LOG_PATH)

# 报告路径
REPORT_PATH = os.path.join(BASE_PATH, "reports")
if not os.path.exists(REPORT_PATH):
    os.makedirs(REPORT_PATH)

# 默认浏览器
DEFAULT_BROWSER = "chrome"

# ChromeDriver 缓存路径，可由环境变量覆盖。
CHROMEDRIVER_PATH = os.getenv(
    "CHROMEDRIVER_PATH",
    os.path.join(
        os.path.expanduser("~"),
        ".cache",
        "selenium",
        "chromedriver",
        "win64",
        "159.0.8154.59",
        "chromedriver.exe",
    ),
)

# 元素等待超时时间
ELEMENT_TIMEOUT = 10