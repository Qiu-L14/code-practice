import sys
from pathlib import Path
# 定位到 blackHouse 文件夹
BASE = Path(__file__).parent.parent
sys.path.insert(0, str(BASE))

from api import calc
import pytest

class TestCalc:
    def setup_method(self):
        print("打开计算器")

    def test_01_add(self):
        # 这里记得给add传参数，calc.add()如果需要入参要补上
        result = calc.add(1,2)
        print(f'结果是：{result}')
        pass
