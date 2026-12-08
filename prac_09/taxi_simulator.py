"""
CP1404/CP5632 Practical
Taxi Simulator program demonstrating polymorphism.
"""

from prac_09.taxi import Taxi  # 如果在同一文件夹，直接用 from taxi import Taxi
from prac_09.silver_service_taxi import SilverServiceTaxi  # 同上


def main():
    """Run the taxi simulator."""
    print("Let's drive!")


    taxis = [
        Taxi("Prius", 100, 1.23),
        SilverServiceTaxi("Limo", 100, 2, 1.23),
        SilverServiceTaxi("Hummer", 200, 4, 1.23)
    ]

    current_taxi = None
    total_bill = 0.0

    print_menu()
    choice = input(">>> ").lower()

    while choice != "q":
        if choice == "c":
            current_taxi = choose_taxi(taxis)
        elif choice == "d":
            if current_taxi is None:
                print("You need to choose a taxi before you can drive")
            else:
                # 调用 drive 方法并返回本次花费
                trip_cost = drive_taxi(current_taxi)
                total_bill += trip_cost
        else:
            print("Invalid option")

        print(f"Bill to date: ${total_bill:.2f}")
        print_menu()
        choice = input(">>> ").lower()

    # 退出程序
    print(f"Total trip cost: ${total_bill:.2f}")
    print("Taxis are now:")
    for i, taxi in enumerate(taxis):
        print(f"{i} - {taxi}")


def print_menu():
    """Print the main menu."""
    print("q)uit, c)hoose taxi, d)rive")


def choose_taxi(taxis):
    """Display available taxis and let the user choose one."""
    print("Taxis available: ")
    for i, taxi in enumerate(taxis):
        print(f"{i} - {taxi}")

    try:
        taxi_choice = int(input("Choose taxi: "))
        # 检查索引是否在合法范围内
        if 0 <= taxi_choice < len(taxis):
            return taxis[taxi_choice]
        else:
            print("Invalid taxi choice")
    except ValueError:
        print("Invalid taxi choice")


    return None


def drive_taxi(taxi):
    """Drive the chosen taxi and return the fare cost."""
    # 重置计价器（开始新的一单）
    taxi.start_fare()

    distance = int(input("Drive how far? "))
    taxi.drive(distance)

    # 获取车费
    fare = taxi.get_fare()
    print(f"Your {taxi.name} trip cost you ${fare:.2f}")

    return fare


if __name__ == "__main__":
    main()