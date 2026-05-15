output "lambda_function_arn" {
  description = "Lambda function ARN"
  value       = aws_lambda_function.love_letter.arn
}

output "lambda_function_name" {
  description = "Lambda function name"
  value       = aws_lambda_function.love_letter.function_name
}

output "schedule_arn" {
  description = "EventBridge schedule ARN"
  value       = aws_scheduler_schedule.daily.arn
}

output "sender_identity_arn" {
  description = "SES sender email identity ARN"
  value       = aws_ses_email_identity.sender.arn
}
