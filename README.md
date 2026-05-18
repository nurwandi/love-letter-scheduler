# love-letter-scheduler

Automated good morning messages as Bowser Jr., powered by AI and delivered via email.

<p align="center">
  <img src="https://media1.tenor.com/m/ArLTKcmEVbsAAAAC/fighting-stance-bowser-jr.gif" alt="Bowser Jr.">
</p>

## Architecture

```
EventBridge Scheduler (daily 6AM AEST) → Lambda (Python 3.12) → Groq API → SES (HTML email)
```

## Stack

- **Runtime:** AWS Lambda (Python 3.12)
- **AI:** Groq (llama-3.1-8b-instant)
- **Email:** Amazon SES
- **Scheduling:** EventBridge Scheduler
- **State:** SSM Parameter Store
- **IaC:** Terraform (HCP Cloud backend)

## HCP Workspace Variables

| Key | Type | Sensitive | Description |
|---|---|---|---|
| `groq_api_key` | Terraform | Yes | Groq API key for AI message generation |
| `sender_email` | Terraform | Yes | Sender email address (must be verified in SES) |
| `recipient_email` | Terraform | Yes | Recipient email address |
| `AWS_ACCESS_KEY_ID` | Environment | Yes | AWS credentials for Terraform provider |
| `AWS_SECRET_ACCESS_KEY` | Environment | Yes | AWS credentials for Terraform provider |
