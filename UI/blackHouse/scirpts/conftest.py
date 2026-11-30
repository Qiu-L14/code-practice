# 放置前后置的文件
import pytest

def pre_op1():
    print("新的")

    yield 

    print("关闭")