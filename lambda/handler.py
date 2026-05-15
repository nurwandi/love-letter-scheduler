import json
import logging
from scheduler import should_send_today, mark_sent
from groq_client import generate_message
from ses_client import send_email

logger = logging.getLogger()
logger.setLevel(logging.INFO)


def lambda_handler(event, context):
    today_weekday, send = should_send_today()

    if not send:
        logger.info(f"Not a send day (weekday={today_weekday}). Skipping.")
        return {"statusCode": 200, "body": json.dumps({"action": "skipped"})}

    logger.info(f"Today is a send day (weekday={today_weekday}). Generating message...")

    message = generate_message()
    logger.info(f"Message generated ({len(message)} chars)")

    send_email(message)
    logger.info("Email sent successfully")

    mark_sent(today_weekday)

    return {
        "statusCode": 200,
        "body": json.dumps({"action": "sent", "message_length": len(message)}),
    }
