# Pilot proof-of-concept script for extracting structured data from 1 FT article.
# Superseded by the 10-article scalable version in 'multi_article_extractor.py'.
# Keeping this for reference and testing.

import os
from openai import OpenAI
from dotenv import load_dotenv

load_dotenv()

# Load API key
client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))

article_text = """
Men and Matters,GKN's Roberts to head Simon,It was not so long ago that the top executives of the big engineering group, Guest Keen and Nettlefolds, 
more than had their hands full dealing with their own problems. Since 1979, the group has got out of its original businesses-, steel and nuts and bolts-and has restructured most of the rest. 
Roy Roberts, managing director, has been intimately involved with all of the changes. He was a participant in the so-called major-generals' revolt in 1977 in which four executive directors, fearing for the group's future, 
wrenched effective management control from a large and unwieldy board. Today,. GKN is back on a healthy growth pattern and, Roberts. 57, who was awarded a CBE in last week's birthday honours, obviously now has the time to offer his insights to others while still keeping his hand on the tiller. 
Earlier this year, he became non-executive deputy chairman of aerospace 
components and mining equipment group, Dowty, and yesterday he emerged as the nonexecutive deputy chairman and chairman elect of process plant contractor Simon Engineering. Roberts points out that he is also looking ahead to 1989 when he will have to retire from GKN and will thus have more time to devote to Simon. He insists though, that this is no rescue job. Simon is in good shape, and Roberts would not have been interested in the job if it had been in trouble and needed major surgery. 
"I have had enough of that sorting my own company out."
"""

messages = [
    {
        "role": "system",
        "content": "You are a historian and structured data extractor. Your job is to extract labelled data from Financial Times articles about Guest, Keen and Nettlefolds (GKN) for historical network analysis."
    },
    {
        "role": "user",
        "content": f"""
Extract the following information from this article, using the format and labels exactly as shown below. If a value is missing or uncertain, write 'Unknown'.

1. SUMMARY (1–2 sentences summarising the article).

2. PEOPLE (one per line):
Full Name | Role/Title | Company (or 'Unknown')

3. ORGANISATIONS (one per line):
Company or Organisation Name

4. EVENTS (one per line):
Source | Target | Relationship_Type | Date (or 'Unknown')

Only use the following Relationship_Type values:
- APPOINTED_TO
- RETIRED_FROM
- PLANS_RETIREMENT_FROM
- RESIGNED_FROM
- CEO_OF
- MERGED_WITH
- ACQUIRED
- BLOCKED_MERGER_WITH
- WON_CONTRACT_FROM
- INTERNAL_REORG
- OTHER (use only if no above category fits)

ARTICLE:
{article_text}
"""
    }
]

response = client.chat.completions.create(
    model="gpt-4",
    messages=messages,
    temperature=0
)

print(response.choices[0].message.content)