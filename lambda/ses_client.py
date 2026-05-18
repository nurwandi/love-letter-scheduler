import os
import random
import boto3

ses = boto3.client("ses")

GIFS = [
    "https://media1.tenor.com/m/MaA4-hf2xPwAAAAC/bowserj-super-mario-galaxy-movie.gif",
    "https://media1.tenor.com/m/K86jKKzdNeQAAAAC/hitting-the-ground-with-the-weapon-bowser-jr.gif",
    "https://media1.tenor.com/m/EF4GEIOsxU4AAAAC/nintendo-nintendo-switch-2.gif",
    "https://media1.tenor.com/m/XjXAnmqZPHIAAAAC/bowser-jr-mario-galaxy-movie.gif",
    "https://media1.tenor.com/m/efIsyY2rbE0AAAAC/bowser-jr-bowser.gif",
    "https://media1.tenor.com/m/2zpoxqid4hEAAAAC/game-on-bowser-jr.gif",
    "https://media1.tenor.com/m/EzC5zWeG2VgAAAAC/bowser-jr-tantrum.gif",
]

SENDER = os.environ.get("SENDER_EMAIL", "princeofkoopa@gmail.com")
SENDER_NAME = "Bowser Jr."
SUBJECT = "Good Morning, Princess! \u2b50"

HTML_TEMPLATE = """<!DOCTYPE html>
<html>
<head><meta charset="utf-8"></head>
<body style="margin:0;padding:0;background-color:#FFF8F0;font-family:Georgia,serif;">
  <table width="100%" cellpadding="0" cellspacing="0" style="background-color:#FFF8F0;padding:40px 20px;">
    <tr><td align="center">
      <table width="500" cellpadding="0" cellspacing="0" style="background-color:#FFFFFF;border-radius:12px;box-shadow:0 2px 8px rgba(0,0,0,0.08);">
        <tr><td style="background-color:#FF8C42;padding:24px;text-align:center;border-radius:12px 12px 0 0;">
          <span style="font-size:36px;">\U0001f31f</span>
          <h1 style="margin:8px 0 0;color:#FFFFFF;font-size:22px;font-weight:normal;">Good Morning, Princess!</h1>
        </td></tr>
        <tr><td style="padding:24px 28px;text-align:center;">
          <img src="{gif_url}" alt="Bowser Jr." style="max-width:100%;border-radius:8px;">
        </td></tr>
        <tr><td style="padding:16px 28px 32px;">
          <p style="color:#5D4037;font-size:16px;line-height:1.7;margin:0;">{message}</p>
        </td></tr>
        <tr><td style="padding:0 28px 28px;text-align:right;">
          <p style="color:#FF8C42;font-size:14px;margin:0;font-style:italic;">With love,<br><strong>Bowser Jr. \U0001f422</strong></p>
        </td></tr>
      </table>
    </td></tr>
  </table>
</body>
</html>"""


def send_email(message):
    recipient = os.environ["RECIPIENT_EMAIL"]
    gif_url = random.choice(GIFS)
    html_body = HTML_TEMPLATE.format(message=message, gif_url=gif_url)
    plain_body = f"{message}\n\n— Bowser Jr."

    ses.send_email(
        Source=f"{SENDER_NAME} <{SENDER}>",
        Destination={"ToAddresses": [recipient]},
        Message={
            "Subject": {"Data": SUBJECT, "Charset": "UTF-8"},
            "Body": {
                "Html": {"Data": html_body, "Charset": "UTF-8"},
                "Text": {"Data": plain_body, "Charset": "UTF-8"},
            },
        },
    )
