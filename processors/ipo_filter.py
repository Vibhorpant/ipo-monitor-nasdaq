THRESHOLD = 200000000

def filter_today_large_ipos(ipo_list, today_date):
    return [
        ipo for ipo in ipo_list
        if ipo["ipo_date"] == today_date
        and ipo["offer_amount"] >= THRESHOLD
    ]
