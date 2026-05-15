data "archive_file" "lambda_code" {
  type        = "zip"
  source_dir  = "${path.module}/../lambda"
  output_path = "${path.module}/../lambda-code.zip"
  excludes    = ["requirements.txt"]
}

resource "aws_lambda_layer_version" "requests" {
  filename            = "${path.module}/../lambda-layer.zip"
  layer_name          = "love-letter-requests"
  compatible_runtimes = ["python3.12"]
  source_code_hash    = filebase64sha256("${path.module}/../lambda-layer.zip")
}

resource "aws_lambda_function" "love_letter" {
  function_name    = "love-letter-scheduler"
  role             = aws_iam_role.lambda.arn
  handler          = "handler.lambda_handler"
  runtime          = "python3.12"
  timeout          = 30
  memory_size      = 128
  filename         = data.archive_file.lambda_code.output_path
  source_code_hash = data.archive_file.lambda_code.output_base64sha256
  layers           = [aws_lambda_layer_version.requests.arn]

  environment {
    variables = {
      GROQ_API_KEY    = var.groq_api_key
      SENDER_EMAIL    = var.sender_email
      RECIPIENT_EMAIL = var.recipient_email
    }
  }
}
