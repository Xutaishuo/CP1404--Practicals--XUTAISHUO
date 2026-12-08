"""
CP1404/CP5632 Practical
Test for the SilverServiceTaxi class.
"""

from prac_09.silver_service_taxi import \
    SilverServiceTaxi  # 如果在同一文件夹，直接用 from silver_service_taxi import SilverServiceTaxi


def main():
    """Test the SilverServiceTaxi fare calculations."""
    # 题目提示：基础单价是 1.23 (因为 1.23 * 2 * 18 + 4.5 = 48.78)
    # 创建一辆名为 "Hummer"，燃料 200，fanciness 为 2，基础单价 $1.23 的车
    hummer = SilverServiceTaxi("Hummer", 200, 2, 1.23)

    # 1. 测试初始状态
    print(hummer)
    # 此时 fanciness = 2，所以单价变成了 1.23 * 2 = 2.46
    assert hummer.price_per_km == 2.46

    # 2. 测试行驶 18 km 并计算车费
    hummer.drive(18)

    # 计算验证：(2.46 * 18) + 4.50 = 44.28 + 4.50 = 48.78
    expected_fare = 48.78
    actual_fare = hummer.get_fare()

    print(f"Expected fare: ${expected_fare:.2f}")
    print(f"Actual fare: ${actual_fare:.2f}")

    # 使用 assert 断言（如果结果不相等，程序会在此处崩溃报错）
    assert actual_fare == expected_fare, f"Fare was {actual_fare}, expected {expected_fare}"

    # 3. 测试重新开始计费后，flagfall 是否只加一次
    hummer.start_fare()
    hummer.drive(10)
    # 10 * 2.46 + 4.50 = 24.60 + 4.50 = 29.10
    assert hummer.get_fare() == 29.10

    print("All tests passed successfully!")


if __name__ == "__main__":
    main()