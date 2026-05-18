variable "aws_region" {
  description = "AWS region"
  type        = string
  default     = "ap-southeast-3"
}

variable "recipient_email" {
  description = "Recipient email address"
  type        = string
  sensitive   = true
}

variable "sender_email" {
  description = "Sender email address"
  type        = string
}

variable "groq_api_key" {
  description = "Groq API key"
  type        = string
  sensitive   = true
}
