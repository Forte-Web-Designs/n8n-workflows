#!/usr/bin/env python3
"""
Categorize and move n8n workflow JSON files into smart category folders.
"""
import os
import shutil
from pathlib import Path
from collections import defaultdict

# Base paths
BASE_DIR = Path(r"d:\Workspace\N8NWorkflows")
SOURCE_DIR = BASE_DIR / "n8n-workflows-main" / "n8n-workflows-main" / "workflows"

# Category mapping - folder names (case-insensitive) to target categories
CATEGORY_MAPPING = {
    "AI_Automation": [
        "openai", "ai", "langchain", "anthropic", "claude", "huggingface",
        "cohere", "pinecone", "qdrant", "weaviate", "chroma"
    ],
    "Communication": [
        "gmail", "gmailtool", "email", "telegram", "telegramtool", "slack",
        "discord", "discordtool", "whatsapp", "twilio", "sendgrid", "postmark",
        "mailgun", "sendinblue", "smtp", "imap", "mattermost", "rocketchat",
        "microsoftteams", "zoom", "gotomeeting"
    ],
    "Social_Media": [
        "twitter", "linkedin", "facebook", "instagram", "tiktok", "reddit",
        "youtube", "pinterest", "snapchat", "medium", "buffer", "hootsuite"
    ],
    "Content_Creation": [
        "bannerbear", "cloudconvert", "imagekit", "tinify", "pdf", "pandoc",
        "htmlcsstoimage", "apitemplateio", "canva", "figma", "pexels", "unsplash",
        "elevenlabs", "stabilityai", "midjourney", "dalle", "replicate"
    ],
    "CRM_Sales": [
        "pipedrive", "hubspot", "salesforce", "copper", "keap", "mautic",
        "zohocrm", "freshsales", "closeio", "intercom", "drift", "crisp",
        "zendesk", "freshdesk", "helpscout", "affinity", "capsulecrm",
        "activecampaign", "autopilot", "lemlist", "reply", "apollo"
    ],
    "Data_Processing": [
        "airtable", "airtabletool", "supabase", "mongodb", "mysql", "postgres",
        "elasticsearch", "redis", "extractfromfile", "readbinaryfile", "converttofile",
        "baserow", "nocodb", "questdb", "clickhouse", "snowflake", "bigquery",
        "databricks", "firebolt", "influxdb", "timescale", "duckdb", "csv",
        "json", "xml", "yaml", "xlsx", "spreadsheet", "seatable"
    ],
    "E_Commerce": [
        "shopify", "woocommerce", "stripe", "paypal", "gumroad", "paddle",
        "lemonsqueezy", "magento", "bigcommerce", "squarespace", "wix",
        "ecwid", "printful", "shipstation", "amazon", "ebay", "etsy",
        "square", "mollie", "chargebee", "recurly"
    ],
    "Finance_Accounting": [
        "quickbooks", "xero", "freshbooks", "wave", "plaid", "yodlee",
        "invoice", "billing", "payment", "accounting", "finance", "payroll",
        "expensify", "receipt", "sage", "freeagent", "zohobooks"
    ],
    "Google_Suite": [
        "googlesheets", "googlesheetstool", "googlecalendar", "googlecalendartool",
        "googledrive", "googledrivetool", "googleanalytics", "googlecontacts",
        "googledocs", "googleslides", "googleforms", "googlemeet", "googletasks",
        "googleads", "googlesearch", "googlemybusiness", "googlecloudstorage",
        "googlebigquery", "googlevertexai", "googleworkspace"
    ],
    "HR_Recruitment": [
        "bamboohr", "greenhouse", "lever", "workday", "adp", "gusto",
        "justworks", "rippling", "namely", "personio", "breathehr", "deel",
        "remote", "hibob", "recruitee", "ashbyhq", "hr", "recruitment",
        "onboarding", "payroll", "timekeeping"
    ],
    "Marketing": [
        "mailchimp", "mailerLite", "sendgrid", "postmark", "activecampaign",
        "getresponse", "marketing", "convertkit", "omnisend", "klaviyo",
        "sendfox", "moosend", "campaignmonitor", "constantcontact", "drip",
        "autopilot", "customerio", "brevo", "mailerlite"
    ],
    "Productivity": [
        "asana", "clickup", "monday", "trello", "jira", "notion", "todolist",
        "calendly", "typeform", "jotform", "airtable", "coda", "smartsheet",
        "wrike", "basecamp", "todoist", "ticktick", "microsoft365", "onenote",
        "evernote", "bear", "obsidian", "roam", "anydo", "things", "omnifocus",
        "acuityscheduling", "cal", "calendly", "chili", "schedule"
    ],
    "DevOps_IT": [
        "github", "gitlab", "bitbucket", "netlify", "vercel", "docker", "aws",
        "code", "kubernetes", "terraform", "ansible", "jenkins", "circleci",
        "travisci", "azuredevops", "digitalocean", "heroku", "cloudflare",
        "datadog", "newrelic", "sentry", "pagerduty", "opsgenie", "grafana",
        "prometheus", "elastic", "splunk", "sumologic", "bugsnag", "rollbar"
    ],
    "Integration_Examples": [
        "http", "webhook", "respondtowebhook", "executeworkflow", "schedule",
        "cron", "manual", "aggregate", "filter", "split", "merge", "sort",
        "transform", "if", "switch", "set", "function", "code", "wait",
        "loop", "item", "batch", "sticky", "noop", "movebinarydata",
        "compression", "crypto", "datetime", "html", "markdown", "execute",
        "spreadsheetfile", "xml", "compare", "limit", "removeduplicate",
        "summarize", "increment", "itemlist", "edit", "workflowtrigger",
        "executecommand", "ssh", "ftp", "sftp", "mqtt", "amqp", "rabbitmq",
        "kafka", "redis", "sse", "socketio", "matrix"
    ]
}

def normalize_folder_name(name):
    """Normalize folder name for comparison."""
    return name.lower().replace("-", "").replace("_", "").replace(" ", "")

def categorize_folder(folder_name):
    """Determine which category a folder belongs to."""
    normalized = normalize_folder_name(folder_name)

    for category, keywords in CATEGORY_MAPPING.items():
        for keyword in keywords:
            normalized_keyword = normalize_folder_name(keyword)
            if normalized_keyword in normalized or normalized in normalized_keyword:
                return category

    # Default to Integration_Examples if no match found
    return "Integration_Examples"

def move_workflows():
    """Move all workflow JSON files to appropriate category folders."""
    stats = defaultdict(int)
    file_details = defaultdict(list)

    if not SOURCE_DIR.exists():
        print(f"ERROR: Source directory not found: {SOURCE_DIR}")
        return stats, file_details

    # Get all workflow folders
    workflow_folders = [f for f in SOURCE_DIR.iterdir() if f.is_dir()]
    print(f"Found {len(workflow_folders)} workflow folders\n")

    for workflow_folder in sorted(workflow_folders):
        folder_name = workflow_folder.name
        category = categorize_folder(folder_name)

        # Find all JSON files in this folder
        json_files = list(workflow_folder.glob("*.json"))

        if not json_files:
            continue

        # Create target category folder if it doesn't exist
        target_category_dir = BASE_DIR / category
        target_category_dir.mkdir(exist_ok=True)

        print(f"Processing: {folder_name} -> {category} ({len(json_files)} files)")

        # Copy each JSON file to the target category
        for json_file in json_files:
            target_file = target_category_dir / json_file.name

            # Handle duplicate filenames by appending folder name
            if target_file.exists():
                stem = json_file.stem
                target_file = target_category_dir / f"{stem}_{folder_name}.json"

            try:
                shutil.copy2(json_file, target_file)
                stats[category] += 1
                file_details[category].append({
                    'source_folder': folder_name,
                    'filename': json_file.name,
                    'target': str(target_file)
                })
            except Exception as e:
                print(f"  ERROR copying {json_file.name}: {e}")

    return stats, file_details

def main():
    print("=" * 80)
    print("N8N WORKFLOW CATEGORIZATION AND MIGRATION")
    print("=" * 80)
    print()

    stats, file_details = move_workflows()

    print("\n" + "=" * 80)
    print("MIGRATION SUMMARY")
    print("=" * 80)
    print()

    total_files = sum(stats.values())

    # Print summary by category
    for category in sorted(stats.keys()):
        count = stats[category]
        print(f"{category:30s}: {count:4d} files")

    print("-" * 80)
    print(f"{'TOTAL':30s}: {total_files:4d} files")
    print()

    # Print detailed breakdown
    print("\n" + "=" * 80)
    print("DETAILED BREAKDOWN BY CATEGORY")
    print("=" * 80)
    print()

    for category in sorted(file_details.keys()):
        print(f"\n{category} ({stats[category]} files):")
        print("-" * 80)

        # Group by source folder
        by_folder = defaultdict(list)
        for detail in file_details[category]:
            by_folder[detail['source_folder']].append(detail['filename'])

        for folder in sorted(by_folder.keys()):
            files = by_folder[folder]
            print(f"  {folder}: {len(files)} files")
            if len(files) <= 5:
                for f in files:
                    print(f"    - {f}")
            else:
                for f in files[:3]:
                    print(f"    - {f}")
                print(f"    ... and {len(files) - 3} more")

    print("\n" + "=" * 80)
    print("MIGRATION COMPLETE!")
    print("=" * 80)

if __name__ == "__main__":
    main()
