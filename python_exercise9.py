from datetime import datetime, timedelta
import portion 

start_time = datetime.strptime(input("Start (YYYY-MM-DD HH:MM): "),"%Y-%m-%d %H:%M")

end_time = datetime.strptime(input("End (YYYY-MM-DD HH:MM): "),"%Y-%m-%d %H:%M")

work_interval = portion.closedopen(start_time, end_time)

night = timedelta()

current_day = start_time.date()

while current_day <= end_time.date():
    night_start = datetime.combine(current_day, datetime.min.time())
    night_end = night_start + timedelta(hours=6)

    night_interval = portion.closedopen(night_start, night_end)

    overlap = work_interval & night_interval

    if overlap:
        for interval in overlap:
            night += interval.upper - interval.lower

    current_day += timedelta(days=1)

total = end_time - start_time
effect = total - night

print("Total Duration :", total)
print("Night Duration :", night)
print("Effective Duration :", effect)