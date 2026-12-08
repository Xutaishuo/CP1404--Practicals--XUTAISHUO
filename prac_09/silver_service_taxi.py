"""
CP1404/CP5632 Practical
SilverServiceTaxi class, inheriting from Taxi.
"""

from prac_09.taxi import Taxi  # 如果在同一文件夹，直接用 from taxi import Taxi


class SilverServiceTaxi(Taxi):
    """Represent a SilverServiceTaxi, a premium version of a Taxi."""

    # 类变量（Class Variable），所有对象共享
    flagfall = 4.50

    def __init__(self, name, fuel, fanciness, price_per_km):
        """Initialise a SilverServiceTaxi instance.

        fanciness: float, multiplier for the base price_per_km
        """
        # 调用父类 Taxi 的构造函数
        super().__init__(name, fuel, price_per_km)
        self.fanciness = fanciness
        # 根据豪华程度放大每公里单价
        self.price_per_km *= fanciness

    def get_fare(self):
        """Return the price for the taxi trip, including the flagfall."""
        # 父类的车费 + 本次行程的附加费
        return super().get_fare() + self.flagfall

    def __str__(self):
        """Return a string with the extra flagfall information."""
        # 复用父类的 __str__，并在末尾加上 flagfall 信息
        return f"{super().__str__()} plus flagfall of ${self.flagfall:.2f}"