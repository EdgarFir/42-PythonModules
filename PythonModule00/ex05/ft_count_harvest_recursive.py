def ft_count_harvest_recursive():
    """
    Docstring for ft_count_harvest_iterative
    """

    days = int(input("Days until harvest: "))

    def recursive(day):
        if day > days:
            return
        print(f"Day: {day}")
        recursive(day + 1)
    recursive(1)
    print("Harvest time!")
