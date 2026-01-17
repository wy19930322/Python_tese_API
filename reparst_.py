import requests
import pytest

# 最简GET接口测试用例：测试百度首页可访问
def test_baidu_get():
    res = requests.get("https://www.baidu.com", timeout=5)
    assert res.status_code == 200

if __name__ == "__main__":
    # 执行测试并生成独立HTML报告（Jenkins兼容）
    pytest.main([
        "-v",
        __file__,
        "--html=test_report.html",  # 直接生成到当前目录，Jenkins易识别
        "--self-contained-html"     # 关键：独立HTML，Jenkins中样式不丢
    ])