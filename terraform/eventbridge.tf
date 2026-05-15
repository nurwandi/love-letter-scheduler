resource "aws_scheduler_schedule_group" "love_letter" {
  name = "love-letter"
}

resource "aws_scheduler_schedule" "daily" {
  name       = "love-letter-daily"
  group_name = aws_scheduler_schedule_group.love_letter.name

  flexible_time_window {
    mode                      = "FLEXIBLE"
    maximum_window_in_minutes = 15
  }

  schedule_expression          = "cron(0 6 * * ? *)"
  schedule_expression_timezone = "Australia/Melbourne"

  target {
    arn      = aws_lambda_function.love_letter.arn
    role_arn = aws_iam_role.scheduler.arn
  }
}
