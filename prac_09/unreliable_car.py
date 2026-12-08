"""
CP1404/CP5632 Practical
UnreliableCar class, inheriting from Car.
"""

import random
from prac_09.car import Car  # 如果在同一文件夹，直接用 from car import Car


class UnreliableCar(Car):
    """Represent a Car with a reliability percentage."""

    def __init__(self, name, fuel, reliability):
        """Initialise an UnreliableCar instance.

        reliability: float, a percentage (0 to 100) chance that the car will drive.
        """
        super().__init__(name, fuel)
        self.reliability = reliability

    def drive(self, distance):
        """Drive the car based on its reliability.

        Generate a random number between 0 and 100.
        If the number is less than the car's reliability, drive the distance.
        Otherwise, the car does not drive (returns 0).
        """
        # 1. 生成临时随机数，不存为 self 属性
        random_number = random.uniform(0, 100)

        # 2. 判断随机数是否小于可靠性
        if random_number < self.reliability:
            # 调用父类的 drive 方法，并返回实际行驶的距离
            distance_driven = super().drive(distance)
            return distance_driven
        else:
            # 车抛锚了，没开动，返回 0
            return 0