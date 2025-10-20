# n8n Demo Workflows - Build Instructions
## Build these tonight for HandL Agency call tomorrow

---

## DEMO 1: AI Email Intelligence System

**Time to build:** 30 minutes
**Complexity:** Beginner-friendly
**Why it wins:** Directly shows Gmail AI capabilities

### What You Need:
- n8n instance (cloud or self-hosted)
- OpenAI API key
- Google Sheets access
- (Optional) Slack webhook

### Step-by-Step Build:

**Step 1: Create new workflow in n8n**

**Step 2: Add Manual Trigger node**
- This lets you test without real emails
- Click to add node > Trigger > Manual Trigger

**Step 3: Add "Set" node for sample email**
- Add node > Data > Set
- Name it: "Sample Email Data"
- Add these fields:
  - `from`: "client@example.com"
  - `subject`: "URGENT: Website is down"
  - `body`: "Hi, our website has been down for 2 hours. We're losing sales. Can you help ASAP? This is costing us money every minute."
  - `date`: Use current date

**Step 4: Add OpenAI Chat node**
- Add node > AI > OpenAI Chat Model
- Connect your OpenAI API key
- Model: gpt-4o-mini (cheaper for demo)
- Prompt:
```
Analyze this email and extract key information.

From: {{ $json.from }}
Subject: {{ $json.subject }}
Body: {{ $json.body }}

Return ONLY valid JSON with this structure:
{
  "category": "Client Request" | "Internal" | "Lead" | "Invoice" | "Spam",
  "urgency": "High" | "Medium" | "Low",
  "sentiment": "Positive" | "Neutral" | "Negative" | "Urgent",
  "action_items": ["action 1", "action 2"],
  "summary": "one sentence summary",
  "suggested_response_tone": "description of how to respond"
}
```

**Step 5: Add "Code" node to parse JSON**
- Add node > Data > Code
- Name it: "Parse AI Response"
- JavaScript code:
```javascript
const aiResponse = $input.first().json.message.content;
const parsed = JSON.parse(aiResponse);

return [{
  json: {
    from: $('Sample Email Data').first().json.from,
    subject: $('Sample Email Data').first().json.subject,
    category: parsed.category,
    urgency: parsed.urgency,
    sentiment: parsed.sentiment,
    action_items: parsed.action_items.join('; '),
    summary: parsed.summary,
    response_tone: parsed.suggested_response_tone,
    processed_date: new Date().toISOString()
  }
}];
```

**Step 6: Add Google Sheets node**
- Add node > App > Google Sheets
- Operation: Append
- Connect your Google account
- Create a new sheet called "Email Intelligence Demo"
- Add headers: From | Subject | Category | Urgency | Sentiment | Action Items | Summary | Response Tone | Processed Date
- Map all fields from previous node

**Step 7: Add IF node for urgency check**
- Add node > Flow > IF
- Condition: `{{ $json.urgency }}` equals "High"

**Step 8: Add Slack notification (optional)**
- Add node > App > Slack
- Connect to "true" output of IF node
- Channel: your demo channel
- Message:
```
URGENT EMAIL ALERT

From: {{ $json.from }}
Subject: {{ $json.subject }}
Summary: {{ $json.summary }}

Action needed: {{ $json.action_items }}
```

### Testing the Workflow:
1. Click "Execute Workflow"
2. Watch each node light up green
3. Check your Google Sheet for the new row
4. Check Slack for notification (if urgent)

### Demo Script for Call:
"This workflow monitors incoming emails and uses AI to categorize them, extract action items, and flag urgent ones. Watch what happens when I run this..."

[Click execute]

"See how it:
- Identified this as a Client Request
- Marked it as High urgency
- Extracted the action items
- Logged everything to Google Sheets
- Sent a Slack alert because it's urgent

For your Gmail AI Responder project, this is the foundation. We'd just add:
- Real Gmail trigger instead of manual
- AI drafts the response
- Sends draft for approval
- Auto-sends when approved

That's adding maybe 3 more nodes to what you're seeing here."

### Variations to Impress Them:
- Show multiple email examples (change the sample data and run again)
- Show how it handles spam vs. real requests
- Show how it identifies invoice emails vs. client requests

---

## DEMO 2: Meeting Intelligence System

**Time to build:** 30-40 minutes
**Complexity:** Intermediate
**Why it wins:** Maps directly to their Fathom automation

### What You Need:
- n8n instance
- OpenAI API key
- Google Docs access

### Step-by-Step Build:

**Step 1: Create new workflow**

**Step 2: Add Manual Trigger**

**Step 3: Add "Set" node with sample transcript**
- Name it: "Sample Meeting Transcript"
- Add field `transcript`:
```
Meeting with John from Acme Corp - Oct 21, 2024

Topics discussed:
- New website redesign project
- Budget: $15,000
- Timeline: Need it done by December 15th
- Key pages: Home, About, Services, Contact, Blog
- John mentioned their current site is outdated and not mobile-friendly
- They're getting complaints from customers
- Wants to see initial designs by November 1st
- Discussed hosting options - they prefer managed hosting
- John will send brand guidelines by end of week
- Agreed to schedule follow-up call for October 28th at 2pm
- Action items: We'll draft proposal, John sends brand guidelines, team reviews current analytics

John seemed excited about the project. Good fit for our services.
```

**Step 4: Add OpenAI Chat node**
- Model: gpt-4o-mini
- Prompt:
```
Analyze this meeting transcript and extract structured information.

Transcript:
{{ $json.transcript }}

Return ONLY valid JSON with this structure:
{
  "meeting_summary": "2-3 sentence summary of the meeting",
  "key_decisions": ["decision 1", "decision 2", "decision 3"],
  "action_items": [
    {"task": "task description", "owner": "who's responsible"},
    {"task": "task description", "owner": "who's responsible"}
  ],
  "next_steps": ["step 1", "step 2"],
  "follow_up_date": "YYYY-MM-DD if mentioned, or null",
  "follow_up_time": "HH:MM if mentioned, or null",
  "budget_mentioned": "amount if discussed, or null",
  "sentiment": "Positive" | "Neutral" | "Negative"
}
```

**Step 5: Add "Code" node to parse and format**
- Name it: "Format Meeting Data"
- Code:
```javascript
const aiResponse = $input.first().json.message.content;
const data = JSON.parse(aiResponse);

// Format action items as bulleted list
const actionItemsList = data.action_items
  .map(item => `- ${item.task} (Owner: ${item.owner})`)
  .join('\n');

// Format key decisions
const decisionsList = data.key_decisions
  .map(decision => `- ${decision}`)
  .join('\n');

// Format next steps
const nextStepsList = data.next_steps
  .map(step => `- ${step}`)
  .join('\n');

return [{
  json: {
    summary: data.meeting_summary,
    decisions: decisionsList,
    action_items: actionItemsList,
    next_steps: nextStepsList,
    follow_up_date: data.follow_up_date,
    follow_up_time: data.follow_up_time,
    budget: data.budget_mentioned,
    sentiment: data.sentiment,
    meeting_date: new Date().toISOString().split('T')[0]
  }
}];
```

**Step 6: Add "Set" node to create document content**
- Name it: "Create Doc Content"
- Add field `document_content`:
```
MEETING SUMMARY
Date: {{ $json.meeting_date }}

OVERVIEW
{{ $json.summary }}

KEY DECISIONS
{{ $json.decisions }}

ACTION ITEMS
{{ $json.action_items }}

NEXT STEPS
{{ $json.next_steps }}

FOLLOW-UP
{{ $json.follow_up_date ? "Scheduled for " + $json.follow_up_date + " at " + $json.follow_up_time : "Not scheduled yet" }}

{{ $json.budget ? "Budget Discussed: " + $json.budget : "" }}

Meeting Sentiment: {{ $json.sentiment }}
```

**Step 7: Add Google Docs node**
- Operation: Create a Document
- Document Name: `Meeting Notes - {{ $json.meeting_date }}`
- Content: `{{ $json.document_content }}`

**Step 8: Add Google Sheets log (optional)**
- Append row to "Meeting Log" sheet
- Columns: Date | Summary | Budget | Follow-up Date | Sentiment | Doc Link

### Testing:
1. Execute workflow
2. Check that Google Doc was created
3. Verify all sections are populated correctly
4. Check Google Sheet log

### Demo Script:
"This takes raw meeting notes or transcripts and automatically structures them. Watch..."

[Execute workflow]

"See what it did:
- Created a professional meeting summary
- Extracted all decisions made
- Listed action items with owners
- Identified next steps
- Found the follow-up date mentioned in conversation
- Created a formatted Google Doc

For your Fathom integration, we're just swapping the trigger:
- Fathom sends transcript via webhook
- Everything you just saw happens automatically
- Add calendar invite creation for follow-up
- Email the summary to attendees
- Done

The hard part - the AI intelligence - is already working here."

---

## DEMO 3: Invoice Intelligence & Auto-Logging

**Time to build:** 40-45 minutes
**Complexity:** Intermediate
**Why it wins:** Solves their Complex Automation need

### What You Need:
- n8n instance
- OpenAI API key (with vision capabilities)
- Google Sheets access
- Sample invoice PDF

### Step-by-Step Build:

**Step 1: Create sample invoice**
- Create a simple invoice in Google Docs or Word
- Include: Company name, invoice number, date, amount, line items, tax
- Save as PDF
- Upload to a test folder

**Step 2: Create new workflow**

**Step 3: Add Manual Trigger**

**Step 4: Add "Read Binary File" node**
- File Path: path to your sample invoice PDF
- Or use "HTTP Request" to fetch from URL

**Step 5: Add "Extract from File" node**
- File Type: PDF
- This converts PDF to text

**Step 6: Add OpenAI Chat node**
- Model: gpt-4o-mini
- Prompt:
```
Extract invoice data from this text.

Invoice Text:
{{ $json.data }}

Return ONLY valid JSON with this structure:
{
  "vendor_name": "company name",
  "invoice_number": "invoice number",
  "invoice_date": "YYYY-MM-DD",
  "due_date": "YYYY-MM-DD",
  "amount_subtotal": "number only",
  "tax_amount": "number only",
  "total_amount": "number only",
  "currency": "USD or other",
  "line_items": [
    {"description": "item", "amount": "number"}
  ],
  "payment_terms": "terms if mentioned",
  "category": "best guess at expense category"
}

If any field is not found, use null.
```

**Step 7: Add "Code" node to validate and format**
- Name it: "Validate Invoice Data"
- Code:
```javascript
const aiResponse = $input.first().json.message.content;
const invoice = JSON.parse(aiResponse);

// Validate data quality
const warnings = [];

if (!invoice.invoice_number) {
  warnings.push("Missing invoice number");
}

if (!invoice.total_amount || invoice.total_amount === "null") {
  warnings.push("Could not extract total amount");
}

// Check for potential duplicates (in real system, would query existing data)
const isDuplicate = false; // Placeholder

// Flag if amount is unusually high
const isHighValue = parseFloat(invoice.total_amount) > 1000;

return [{
  json: {
    vendor: invoice.vendor_name,
    invoice_number: invoice.invoice_number,
    date: invoice.invoice_date,
    due_date: invoice.due_date,
    subtotal: parseFloat(invoice.amount_subtotal),
    tax: parseFloat(invoice.tax_amount),
    total: parseFloat(invoice.total_amount),
    currency: invoice.currency,
    category: invoice.category,
    payment_terms: invoice.payment_terms,
    warnings: warnings.join('; ') || 'None',
    needs_review: warnings.length > 0 || isHighValue,
    processed_date: new Date().toISOString(),
    status: 'Pending Review'
  }
}];
```

**Step 8: Add Google Sheets node**
- Operation: Append
- Sheet: "Invoice Tracker Demo"
- Headers: Vendor | Invoice # | Date | Due Date | Subtotal | Tax | Total | Currency | Category | Warnings | Needs Review | Processed Date | Status
- Map all fields

**Step 9: Add IF node**
- Condition: `{{ $json.needs_review }}` equals true

**Step 10: Add Slack or Email node (from IF true branch)**
- Message:
```
INVOICE NEEDS REVIEW

Vendor: {{ $json.vendor }}
Amount: {{ $json.currency }} {{ $json.total }}
Invoice #: {{ $json.invoice_number }}

Warnings: {{ $json.warnings }}

Please review in the Invoice Tracker sheet.
```

### Testing:
1. Execute workflow
2. Verify PDF was read correctly
3. Check extracted data accuracy
4. Verify Google Sheet entry
5. Check notification if flagged for review

### Demo Script:
"This handles invoice processing automatically. Let me show you..."

[Execute workflow]

"Watch what happened:
- Read the PDF invoice
- AI extracted all the key data points
- Validated the information
- Flagged it because the amount is over $1000
- Logged everything to Google Sheets
- Sent notification for manual review

For your FreeAgent automation:
- Connect to FreeAgent Smart Capture
- Pull invoices automatically
- Everything you just saw happens
- Push data to FreeAgent via API
- Done

The intelligent extraction is the hard part, and it's already working here."

---

## BONUS DEMO: Lead Enrichment System (If Time Permits)

**Time to build:** 30 minutes
**Complexity:** Beginner
**Why it wins:** Shows proactive thinking about their lead gen

### Quick Build:

**Nodes:**
1. Manual Trigger
2. Set node (sample lead data: name, email, company)
3. HTTP Request to Clearbit API (free tier) or skip and use AI
4. OpenAI Chat node (research the company and score lead quality)
5. Google Sheets (add enriched lead)
6. IF node (high-quality lead?)
7. Slack notification (alert sales team)

**Demo script:**
"Since you mentioned wanting to generate more leads, here's a bonus idea..."

---

## PRE-CALL TESTING CHECKLIST

Tonight before bed:
- [ ] Build all 3 demo workflows
- [ ] Test each one end-to-end (run them 2-3 times each)
- [ ] Screenshot successful results
- [ ] Create clean Google Sheets with proper headers
- [ ] Clear any test data that looks messy
- [ ] Organize n8n canvas neatly (align nodes, add sticky notes with labels)
- [ ] Save each workflow with clear name: "DEMO - Email Intelligence", etc.
- [ ] Test screen sharing on your computer
- [ ] Have sample data ready to swap in different examples

Tomorrow morning before call:
- [ ] Open n8n in browser
- [ ] Open Google Sheets results tabs
- [ ] Test one more time
- [ ] Have call prep doc open for reference
- [ ] Clear browser notifications/distractions
- [ ] Test audio/video

---

## TIPS FOR THE DEMOS

**Make them visual:**
- Use n8n's sticky notes to label sections
- Keep nodes aligned and organized
- Use different colors for different workflow stages

**Make them impressive but simple:**
- Don't over-complicate
- Focus on the "wow" factor of AI intelligence
- Show results, not just process

**Prepare variations:**
- Have 2-3 different sample emails ready
- Have different meeting scenarios
- Have different invoice examples
- Shows flexibility and robustness

**Be ready to explain:**
- "How long did this take to build?" (30 minutes)
- "Can this handle errors?" (Yes, we add error handling in production)
- "What if the AI gets it wrong?" (We add validation and review steps)
- "What does this cost to run?" (Pennies per execution)

---

## TROUBLESHOOTING

**If OpenAI node fails:**
- Check API key is valid
- Check you have credits
- Try gpt-3.5-turbo instead of gpt-4o-mini (cheaper)
- Simplify the prompt

**If Google Sheets fails:**
- Re-authenticate your Google account
- Make sure sheet exists
- Check headers match exactly
- Try manual append first

**If PDF extraction fails:**
- Make sure PDF has actual text (not just image)
- Try simpler PDF
- Have backup plan: "In production we'd handle image-based PDFs with OCR"

**If demo is too slow:**
- Use gpt-3.5-turbo (faster)
- Reduce sample data size
- Pre-run workflows and show results instead

---

## CONFIDENCE BUILDER

**Remember:**
- These demos don't need to be perfect
- They just need to show you can deliver
- You're already ahead of 90% of freelancers who show up with nothing
- The fact you built these overnight shows speed and initiative
- You've got Claude backing you up on technical questions
- You understand their business (marketing agency pain)

**You're going to crush this call.**

Build these tonight, test them, get good sleep, and show them tomorrow what you can do.
