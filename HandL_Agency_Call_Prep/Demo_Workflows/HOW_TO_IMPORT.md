# How to Import and Use These Demo Workflows

## Quick Start (5 minutes per workflow)

### Step 1: Import the Workflows into n8n

**For each workflow file:**

1. Open your n8n instance (cloud.n8n.io or self-hosted)
2. Click **"Add workflow"** in the top right
3. Click the **"..."** menu (three dots) in the top right
4. Select **"Import from File"**
5. Choose the JSON file:
   - `1_EMAIL_INTELLIGENCE.json`
   - `2_MEETING_INTELLIGENCE.json`
   - `3_INVOICE_INTELLIGENCE.json`
6. Click **"Import"**

### Step 2: Add Your OpenAI Credential

**All 3 workflows need an OpenAI API key:**

1. Click on any **"OpenAI Analysis"** node (the purple AI node)
2. In the right panel, under **"Credential to connect with"**
3. Click **"Create New Credential"**
4. Enter your OpenAI API key
5. Click **"Save"**
6. The credential will now be shared across all workflows

**Don't have an OpenAI API key?**
- Go to https://platform.openai.com/api-keys
- Sign up or log in
- Create a new API key
- Copy and paste it into n8n

**Cost:** These demos use GPT-4o-mini which costs about $0.01-0.02 per execution. Very cheap for testing.

### Step 3: Test Each Workflow

**For each workflow:**

1. Click **"Test workflow"** button (top right, play icon)
2. Click **"Execute Workflow"**
3. Watch the nodes light up green as they execute
4. Click on the final node to see the output
5. Verify the data looks correct

**Expected results:**
- **Email Intelligence:** Should categorize email as "Client Request", urgency "High", extract action items
- **Meeting Intelligence:** Should create formatted meeting summary with decisions and action items
- **Invoice Intelligence:** Should extract vendor, amounts, line items, and flag for review (over $1000)

---

## What Each Workflow Does

### 1. Email Intelligence System

**Purpose:** Shows AI-powered email categorization and triage

**What happens when you run it:**
1. Simulates receiving an urgent client email
2. AI analyzes and categorizes it (Client Request, High Urgency)
3. Extracts action items and summary
4. Routes to different paths based on urgency
5. Ready to log to Google Sheets or send Slack alerts

**Demo talking points:**
- "This is the foundation of your Gmail AI Responder"
- "In production, we swap Manual Trigger for Gmail Trigger"
- "We add AI response drafting and approval flow"
- "Shows how AI understands context and urgency"

### 2. Meeting Intelligence System

**Purpose:** Shows AI structuring unstructured meeting notes

**What happens when you run it:**
1. Simulates meeting transcript from Fathom
2. AI extracts: summary, decisions, action items, next steps
3. Identifies follow-up date/time mentioned in conversation
4. Extracts budget and timeline details
5. Creates formatted document ready for Google Docs

**Demo talking points:**
- "This maps directly to your Fathom automation"
- "We just connect Fathom API as the trigger"
- "Everything else is already working here"
- "Shows AI can structure unstructured conversations"
- "In production: adds calendar invite, emails attendees, saves to Drive"

### 3. Invoice Intelligence System

**Purpose:** Shows AI extracting structured data from invoices

**What happens when you run it:**
1. Simulates invoice text (PDF, email, or image input)
2. AI extracts: vendor, amounts, dates, line items, categories
3. Validates data quality (checks for missing fields)
4. Routes based on value (high-value invoices flagged for review)
5. Ready to upload to FreeAgent and log to Google Sheets

**Demo talking points:**
- "This solves your FreeAgent automation"
- "AI handles messy PDFs, different formats, even handwritten invoices"
- "Validates data quality automatically"
- "Flags high-value or unusual invoices for review"
- "In production: connects to FreeAgent API and auto-uploads"

---

## Making Them More Impressive (Optional)

### Add Google Sheets Logging

**For Email Intelligence:**
1. Add a **Google Sheets** node after "Check if Urgent"
2. Operation: **Append**
3. Create a sheet with columns: From | Subject | Category | Urgency | Action Items | Processed Date
4. Map the fields from the previous node
5. Now when you run it, data logs to your sheet

**For Meeting Intelligence:**
1. Add a **Google Sheets** node at the end
2. Create a sheet: Meeting Title | Date | Budget | Follow-up Date | Sentiment
3. Logs all meetings automatically

**For Invoice Intelligence:**
1. Add a **Google Sheets** node after "Needs Review?"
2. Create sheet: Vendor | Invoice # | Total | Due Date | Category | Status
3. Tracks all invoices

### Add Slack Notifications

**For high-urgency items:**
1. Add a **Slack** node after the IF node (true branch)
2. Connect your Slack workspace
3. Choose a channel
4. Message: Use the alert_message or create your own
5. Now urgent items ping Slack in real-time

---

## Customizing for the Demo Call

### Change Sample Data

**Want to show different examples during the call?**

**Email Intelligence:**
- Click "Sample Email Data" node
- Edit the `subject` and `body` fields
- Try different scenarios: Lead inquiry, Invoice email, Spam

**Meeting Intelligence:**
- Click "Sample Meeting Transcript" node
- Edit the `transcript` field
- Try different meeting types: Sales call, Team meeting, Client review

**Invoice Intelligence:**
- Click "Sample Invoice Text" node
- Edit the `invoice_text` field
- Try different vendors, amounts, formats

### Run Multiple Variations

**During the call, you can:**
1. Show the first example (urgent email)
2. Edit the data to show a different scenario (low-priority internal email)
3. Run it again to show how AI categorizes differently
4. This proves the system is smart, not hard-coded

---

## Troubleshooting

### "OpenAI node failed"

**Problem:** API key not set or invalid
**Fix:**
1. Click the OpenAI node
2. Edit credential
3. Make sure API key is correct
4. Check you have credits at platform.openai.com

### "Could not parse AI response"

**Problem:** AI returned markdown instead of pure JSON
**Fix:** The workflows already handle this with the parsing code. If it still fails:
1. Check the OpenAI node output (click on it after execution)
2. See what the AI returned
3. The code node should extract JSON from markdown blocks

### "Execution takes too long"

**Problem:** Using slower GPT model
**Fix:** Workflows use `gpt-4o-mini` which is fast. If slow:
1. Check your internet connection
2. OpenAI API might be experiencing delays
3. Try again in a few seconds

---

## During the Call - Demo Script

### Opening:
"Before we dive into your three automations, I built some quick demos last night. Mind if I show you what's possible?"

### For Each Demo:

**1. Introduce it** (10 seconds)
"This is an AI email intelligence system..."

**2. Run it live** (10 seconds)
Click "Execute Workflow", let them watch the nodes light up

**3. Show the output** (20 seconds)
Click the final node, show the structured data

**4. Connect to their need** (20 seconds)
"This is the foundation of your Gmail AI Responder. We just add..."

### Total demo time:
3 demos x 1 minute each = 3 minutes
Plus transitions = 5-8 minutes total

---

## After the Call

### If They Want to See More:
You can share these workflow files with them:
1. Export from n8n (Workflow menu > Export)
2. Send via Upwork chat or email
3. They can import and test themselves

### If They Ask About Other Automations:
You have these demos as templates:
- Lead enrichment = Similar to email intelligence
- Client reporting = Similar to meeting intelligence
- Expense tracking = Similar to invoice intelligence

You can build variations quickly using these as starting points.

---

## Final Checklist Before Call

- [ ] All 3 workflows imported
- [ ] OpenAI credential added and working
- [ ] Each workflow tested and executes successfully
- [ ] n8n canvas is clean and organized
- [ ] Sample data is realistic and impressive
- [ ] You understand what each node does
- [ ] You can explain how this extends to their needs
- [ ] Screen share tested and ready

---

## You're Ready!

These workflows prove:
- You can deliver working automation quickly
- You understand AI integration
- You've built exactly what they need (just demo versions)
- You're not making promises, you're showing results

**Go win this project!**
