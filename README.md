# love-letter-scheduler

Automated good morning messages as Bowser Jr., powered by AI and delivered via email.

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
