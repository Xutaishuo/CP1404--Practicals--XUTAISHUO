"""
CP1404/CP5632 Practical
Test for the UnreliableCar class.
"""

from prac_09.unreliable_car import UnreliableCar  # 如果在同一文件夹，直接用 from unreliable_car import UnreliableCar


def main():
    """Test the UnreliableCar reliability logic."""
    # 创建一个可靠性为 30% 的汽车，燃料 100
    unreliable_car = UnreliableCar("Dodgy Car", 100, 30)

    # 尝试开车 100 次，每次开 1 公里
    successful_drives = 0
    total_distance = 0
    attempts = 100

    print(f"Testing a car with {unreliable_car.reliability}% reliability...")

    for _ in range(attempts):
        # 每次尝试开 1 公里
        distance = unreliable_car.drive(1)
        # drive 方法如果成功会返回 1，失败会返回 0
        if distance > 0:
            successful_drives += 1
            total_distance += distance

    print(f"Attempted to drive {attempts} times.")
    print(f"Car successfully drove {successful_drives} times.")
    print(f"Total distance driven: {total_distance} km.")
    print(f"Current fuel remaining: {unreliable_car.fuel}")

    # 期望结果：
    # 因为是 30% 的可靠性，成功开出的次数应该在 30 次左右（比如 25 - 35 次之间）
    # 如果成功 100 次或者 0 次，说明代码逻辑错了。

    # 测试边界情况：可靠性为 100% 的车应该每次都开
    print("\nTesting a 100% reliable car...")
    reliable_car = UnreliableCar("Always Works", 100, 100)
    distance = reliable_car.drive(50)
    print(f"Drove {distance} km. Expected: 50 km.")

    # 测试边界情况：可靠性为 0% 的车应该永远开不动
    print("\nTesting a 0% reliable car...")
    broken_car = UnreliableCar("Never Works", 100, 0)
    distance = broken_car.drive(50)
    print(f"Drove {distance} km. Expected: 0 km.")


if __name__ == "__main__":
    main()