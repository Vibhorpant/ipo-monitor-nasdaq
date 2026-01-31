from data_sources.ipo_fetcher import fetch_us_ipos
from processors.ipo_filter import filter_today_large_ipos
from notifications.email_sender import send_email
from utils.time_utils import get_today_dubai

def run():
    today = get_today_dubai()
    ipos = fetch_us_ipos()

    qualified = filter_today_large_ipos(ipos, today)

    
    send_email(qualified, today)
    

if __name__ == "__main__":
    run()
