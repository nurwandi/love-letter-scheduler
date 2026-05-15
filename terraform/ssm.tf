resource "aws_ssm_parameter" "schedule" {
  name  = "/love-letter-scheduler/schedule"
  type  = "String"
  value = "{}"

  lifecycle {
    ignore_changes = [value]
  }
}
