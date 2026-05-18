import json
import random
import boto3
from datetime import datetime, timezone, timedelta

ssm = boto3.client("ssm")

AEST = timezone(timedelta(hours=10))
PARAMETER_NAME = "/love-letter-scheduler/schedule"
SEND_DAYS_PER_WEEK = 5


def _get_current_week():
    now = datetime.now(AEST)
    return now.isocalendar()[1], now.weekday(), now


def _load_schedule():
    try:
        resp = ssm.get_parameter(Name=PARAMETER_NAME)
        return json.loads(resp["Parameter"]["Value"])
    except ssm.exceptions.ParameterNotFound:
        return None


def _save_schedule(schedule):
    ssm.put_parameter(
        Name=PARAMETER_NAME,
        Value=json.dumps(schedule),
        Type="String",
        Overwrite=True,
    )


def _pick_days(current_weekday):
    remaining_days = list(range(current_weekday, 7))
    days_to_pick = min(SEND_DAYS_PER_WEEK, len(remaining_days))
    return sorted(random.sample(remaining_days, days_to_pick))


def should_send_today():
    iso_week, today_weekday, now = _get_current_week()
    week_key = f"{now.year}-W{iso_week:02d}"

    schedule = _load_schedule()

    if schedule is None or schedule.get("week") != week_key:
        send_days = _pick_days(today_weekday)
        schedule = {"week": week_key, "send_days": send_days, "sent": []}
        _save_schedule(schedule)

    return today_weekday, today_weekday in schedule["send_days"] and today_weekday not in schedule.get("sent", [])


def mark_sent(weekday):
    schedule = _load_schedule()
    if schedule:
        sent = schedule.get("sent", [])
        if weekday not in sent:
            sent.append(weekday)
            schedule["sent"] = sent
            _save_schedule(schedule)
