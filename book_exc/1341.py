def one():
    # read a double and echo it with field width of 7 and 3 decimal digits
    n = f"{float(input()):.3f}"
    spaces = 7 - len(n)
    res = f"{' ' * spaces}" + n + "\n"
    print(res)

def two():
    # print pi rounded to n decimals (n <= 15)
    import math
    n = int(input())
    print(round(math.pi, n))

def three(d):
    # given a date d in the past print the day of week of that date
    # and also the number of elapsed days until the present day
    import datetime
    today = datetime.date.today()
    elapsed = today - d
    print(f"Today: {today}")
    print(f"Past date: {d}")
    print(f"Elapsed: {elapsed.days} days, Day of week: {d.strftime('%A')}")
