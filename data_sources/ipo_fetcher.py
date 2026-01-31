import requests
from datetime import datetime

NASDAQ_IPO_API = "https://api.nasdaq.com/api/ipo/calendar"

HEADERS = {
    "User-Agent": "Mozilla/5.0",
    "Accept": "application/json",
    "Referer": "https://www.nasdaq.com/",
    "Origin": "https://www.nasdaq.com"
}

def _parse_money(value):
    """
    "$199,999,985" -> 199999985
    """
    if not value:
        return None
    return int(value.replace("$", "").replace(",", "").strip())


def fetch_us_ipos():
    """
    Fetch SAME-DAY (priced) IPOs only
    """
    response = requests.get(NASDAQ_IPO_API, headers=HEADERS, timeout=30)
    response.raise_for_status()

    data = response.json()

    rows = (
        data
        .get("data", {})
        .get("priced", {})
        .get("rows", [])
    )

    ipos = []

    for row in rows:
        try:
            ipo_date = datetime.strptime(
                row["pricedDate"], "%m/%d/%Y"
            ).strftime("%Y-%m-%d")

            ipos.append({
                "ticker": row["proposedTickerSymbol"],
                "ipo_date": ipo_date,
                "price": float(row["proposedSharePrice"]),
                "shares": int(row["sharesOffered"].replace(",", "")),
                "offer_amount": _parse_money(
                    row["dollarValueOfSharesOffered"]
                )
            })

        except Exception:
            continue

    return ipos
