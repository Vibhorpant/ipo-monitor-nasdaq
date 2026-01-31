from data_sources.ipo_fetcher import fetch_us_ipos
from processors.ipo_filter import filter_today_large_ipos
from utils.time_utils import get_today_dubai

ipos = fetch_us_ipos()
today = get_today_dubai()

qualified = filter_today_large_ipos(ipos, today)

print(qualified)
