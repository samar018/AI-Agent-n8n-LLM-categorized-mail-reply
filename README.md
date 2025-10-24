# AI Workflow Automation Agent (n8n + LLM)

An intelligent email automation system that uses n8n workflow automation and Google Gemini AI to automatically categorize incoming emails and generate contextually appropriate replies.

## 🎯 Overview

This project combines the power of n8n workflow automation with Google's Gemini AI to create an intelligent email assistant that can:
- **Automatically detect** new emails in your Gmail inbox
- **Categorize** emails into specific categories (JOB, FINANCIAL, FRIEND, SPAM, OTHER)
- **Generate** contextually appropriate AI-powered replies
- **Send** automated responses based on email category and content

## ✨ Features

- 🤖 **AI-Powered Email Classification**: Automatically categorizes emails using Google Gemini AI
- 📧 **Smart Reply Generation**: Generates contextually appropriate replies based on email category
- 🏷️ **Automatic Labeling**: Tags emails with appropriate Gmail labels
- ⚡ **Real-time Processing**: Triggers on new emails hourly or on-demand
- 🎭 **Category-Based Responses**: Different reply templates for JOB, FINANCIAL, and FRIEND emails
- 🛡️ **Spam Detection**: Identifies and filters out spam/promotional emails

## 🏗️ Architecture

### Components

1. **Gmail Trigger**: Monitors Gmail inbox for new emails
2. **AI Agent**: Orchestrates the workflow using Google Gemini
3. **Label Classifier Tool**: Categorizes emails into specific categories
4. **Summary Tool**: Generates summaries and reply messages
5. **Gmail Reply Node**: Sends automated replies to senders

### Email Categories

- **JOB**: Job offers, interviews, career-related emails
- **FINANCIAL**: Invoices, payments, transactions, statements
- **FRIEND**: Personal, casual, or social emails
- **SPAM**: Promotions, advertisements, bulk content
- **OTHER**: Miscellaneous emails

## 📋 Prerequisites

- n8n account (cloud or self-hosted)
- Google Gmail account
- Google Gemini API key
- Python 3.8+ (for local components)

## 🚀 Setup Instructions

### 1. Clone the Repository

```bash
git clone <repository-url>
cd "AI Workflow Automation Agent (n8n + LLM)"
```

### 2. Install Python Dependencies

```bash
pip install -r requirements.txt
```

### 3. Set Up Gmail API Credentials

1. Go to [Google Cloud Console](https://console.cloud.google.com/)
2. Create a new project or select an existing one
3. Enable the Gmail API
4. Create OAuth 2.0 credentials
5. Download credentials as `credentials.json`
6. Run the authentication script:

```bash
python auth_gmail.py
```

This will generate `token.json` for authenticated Gmail access.

### 4. Import n8n Workflow

1. Open your n8n instance
2. Click on "Workflows" → "Import from File"
3. Select `Automail-final.json`
4. Configure the following credentials in n8n:
   - **Gmail OAuth2**: Connect your Gmail account
   - **Google Gemini API**: Add your Gemini API key

### 5. Configure API Credentials in n8n

#### Gmail Credentials
- Go to Settings → Credentials
- Add new Gmail OAuth2 credential
- Follow the OAuth flow to authorize your Gmail account

#### Google Gemini Credentials
- Go to Settings → Credentials
- Add new Google PaLM API credential
- Enter your Gemini API key

## 📝 Configuration

### Workflow Settings

The workflow can be configured to check for emails at different intervals:
- **Every Hour**: Checks for new emails hourly (default)
- **Custom**: Set your own polling interval

### AI Reply Templates

The AI agent uses category-specific templates:

#### JOB Emails (Formal, Professional)
```
Hello [sender_name], 

Thank you for considering my application. I am excited about the opportunity and available for an interview [available_dates]. Please let me know a suitable time slot or platform for the meeting. 

Best regards,  
[your_name]
```

#### FINANCIAL Emails (Formal, Precise)
```
Hello [sender_name], 

Thank you for sending the invoice [invoice_number]. I have reviewed it and will process the payment by [due_date]. Please let me know if any additional information is required. 

Best regards,  
[your_name]
```

#### FRIEND Emails (Friendly, Casual)
```
Hey [friend_name], 

It's great to hear from you! I'd love to catch up [suggested_time]. Let me know when you're free, and we can plan something fun. 

Cheers,  
[your_name]
```

## 🎮 Usage

### Starting the Workflow

1. Open the workflow in n8n
2. Click "Active" toggle to activate the workflow
3. The workflow will automatically:
   - Check for new emails every hour
   - Process any new emails found
   - Categorize and reply to appropriate emails

### Manual Execution

You can also manually trigger the workflow:
1. Click "Execute Workflow" button
2. Manually trigger the Gmail Trigger node
3. Or use the webhook endpoint

### Monitoring

- Check the workflow execution history in n8n
- Review generated replies before they're sent (if review is enabled)
- Monitor email labels in Gmail

## 📊 Workflow Flow

```
Gmail Trigger (Detects new emails)
    ↓
AI Agent (Orchestrates workflow)
    ↓
Label Classifier Tool (Categorizes email)
    ↓
Summary Tool (Generates reply if needed)
    ↓
Gmail Reply Node (Sends response)
```

## 🔧 Python Backend

The Python FastAPI backend (`main.py`) provides an endpoint for receiving email webhooks (currently minimal implementation). To run:

```bash
uvicorn main:app --reload
```

Endpoint: `POST /emails`

## 📁 Project Structure

```
.
├── Automail-final.json      # Main n8n workflow configuration
├── auth_gmail.py            # Gmail authentication script
├── main.py                  # FastAPI backend
├── requirements.txt         # Python dependencies
├── token.json              # Gmail OAuth token (generated)
└── README.md               # This file
```

## ⚠️ Important Notes

- **Email Privacy**: This workflow accesses your Gmail account. Ensure you trust the n8n instance you're using.
- **Review Replies**: Consider enabling reply review before production use
- **API Costs**: Google Gemini API usage may incur costs based on your usage
- **Rate Limits**: Be aware of Gmail API rate limits
- **Spam Filtering**: The workflow will not reply to SPAM or OTHER category emails

## 🛠️ Troubleshooting

### Common Issues

1. **Authentication Errors**
   - Regenerate `token.json` using `auth_gmail.py`
   - Check Gmail API credentials in Google Cloud Console

2. **Workflow Not Triggering**
   - Verify workflow is activated in n8n
   - Check polling interval settings
   - Ensure Gmail OAuth credentials are valid

3. **AI Not Generating Replies**
   - Verify Gemini API credentials
   - Check API quota limits
   - Review AI agent prompt for errors

## 📚 Technologies Used

- **n8n**: Workflow automation platform
- **Google Gemini AI**: Large language model for email processing
- **Gmail API**: Email management and sending
- **FastAPI**: Python web framework
- **Python**: Backend scripting

## 🤝 Contributing

Contributions are welcome! Please feel free to submit a Pull Request.

## 📄 License

This project is provided as-is for educational and automation purposes.

## 👤 Author

Module 20 - AI Workflow Automation Project

---

**Note**: This is an automated email assistant. Always review AI-generated replies before enabling automatic sending in production environments.

