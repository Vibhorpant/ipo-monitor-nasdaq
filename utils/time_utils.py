from datetime import datetime ,timedelta
import pytz

def get_today_dubai():
    dubai_tz = pytz.timezone("Asia/Dubai")
    now_dubai = datetime.now(dubai_tz)
    yesterday = now_dubai - timedelta(days=0)
    return yesterday.strftime("%Y-%m-%d")


if __name__ == "__main__":
    print(get_today_dubai())
    

