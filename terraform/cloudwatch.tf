resource "aws_cloudwatch_log_group" "lambda" {
  name              = "/aws/lambda/love-letter-scheduler"
  retention_in_days = 14
}
