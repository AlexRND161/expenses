weekly = [100.00, 200.00, 300.00, 400.00, 500.00, 600.00, 700.00]
weekly_s = sum(weekly)
weekly_mid = weekly_s / 7
weekly_min = min(weekly)
weekly_max = max(weekly)
weekly_t = (weekly_min, weekly_max, weekly_s)
print(weekly_t)