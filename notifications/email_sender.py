import smtplib
from email.mime.multipart import MIMEMultipart
from email.mime.text import MIMEText

SMTP_SERVER = "smtp.gmail.com"
SMTP_PORT = 587
SMTP_USER = "your email"
SMTP_PASS = "yours password"


def _build_no_ipo_html(as_of_date):
    return f"""
    <html>
      <body style="font-family: Arial, Helvetica, sans-serif; font-size: 13px;">
        <p><strong>US IPO Monitor</strong></p>

        <p>No qualifying IPOs priced today.</p>

        <div style="font-size: 11px; color: #555;">
          As of: {as_of_date}<br/>
          Source: NASDAQ IPO Calendar
        </div>
      </body>
    </html>
    """


def _build_ipo_table_html(ipos, as_of_date):
    rows_html = ""

    for ipo in ipos:
        rows_html += f"""
        <tr>
            <td>{ipo['ticker']}</td>
            <td>{ipo.get('company', '-')}</td>
            <td align="right">{ipo['price']:.2f}</td>
            <td align="right">{ipo['shares'] }</td>
            <td align="right">{ipo['offer_amount']}</td>
        </tr>
        """

    return f"""
    <html>
      <body style="font-family: Arial, Helvetica, sans-serif; font-size: 13px;">
        <p><strong>US IPOs priced today meeting size criteria</strong></p>

        <table width="100%" cellpadding="6" cellspacing="0" border="1" style="border-collapse: collapse;">
          <tr>
            <th align="left">Symbol</th>
            <th align="left">Company</th>
            <th align="right">Price</th>
            <th align="right">Shares (M)</th>
            <th align="right">Offer Amount ($M)</th>
          </tr>
          {rows_html}
        </table>

        <div style="font-size: 11px; color: #555; margin-top:10px;">
          As of: {as_of_date}<br/>
          Source: NASDAQ IPO Calendar
        </div>
      </body>
    </html>
    """


def send_email(ipos, as_of_date):
    msg = MIMEMultipart("alternative")
    msg["From"] = SMTP_USER
    msg["To"] = SMTP_USER

    if not ipos:
        msg["Subject"] = "US IPO Monitor | No qualifying IPOs today"
        html_body = _build_no_ipo_html(as_of_date)
    else:
        msg["Subject"] = "US IPO Monitor | Priced Today (>$200M)"
        html_body = _build_ipo_table_html(ipos, as_of_date)

    msg.attach(MIMEText(html_body, "html"))

    with smtplib.SMTP(SMTP_SERVER, SMTP_PORT) as server:
        server.starttls()
        server.login(SMTP_USER, SMTP_PASS)
        server.send_message(msg)
