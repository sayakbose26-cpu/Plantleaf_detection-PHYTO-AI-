from google import genai
import mysql.connector
import os
import sys
import html
import time
import re
import base64
from playwright.sync_api import sync_playwright

MAX_RETRIES = 3


def close_database(cursor, db):
    try:
        if cursor:
            cursor.close()
        if db:
            db.close()
    except Exception:
        pass


def get_font_path(filename):
    project_folder = os.path.dirname(os.path.abspath(__file__))
    return os.path.join(project_folder, "fonts", filename)


def load_font_base64(filename):
    font_path = get_font_path(filename)

    if not os.path.exists(font_path):
        print("\nERROR: Font file not found:")
        print(font_path)
        sys.exit()

    with open(font_path, "rb") as font_file:
        return base64.b64encode(font_file.read()).decode("utf-8")


def get_font_family(language_name):
    if language_name == "Bengali":
        return "NotoBengali"
    elif language_name == "Hindi":
        return "NotoHindi"
    return "NotoEnglish"


def clean_markdown(text):
    cleaned_lines = []

    for raw_line in text.splitlines():
        line = raw_line.strip()

        if not line:
            cleaned_lines.append("")
            continue

        if re.match(
            r"^\|?\s*:?-{2,}:?\s*(\|\s*:?-{2,}:?\s*)+\|?$",
            line
        ):
            continue

        line = re.sub(r"^#{1,6}\s*", "", line)
        line = line.replace("**", "")
        line = line.replace("__", "")
        line = line.replace("`", "")
        line = line.replace("|", " — ")
        line = re.sub(r"\*+", "", line)
        line = re.sub(r"(?<!\S)_{1,3}|_{1,3}(?!\S)", "", line)
        line = re.sub(r"[ \t]+", " ", line)

        cleaned_lines.append(line.strip())

    return "\n".join(cleaned_lines)


def create_pdf(report, disease, language_name):

    print("\n==============================")
    print("CREATING PDF USING CHROMIUM...")
    print("==============================")

    english_font = load_font_base64(
        "NotoSans-VariableFont_wdth,wght.ttf"
    )

    bengali_font = load_font_base64(
        "NotoSansBengali-VariableFont_wdth,wght.ttf"
    )

    hindi_font = load_font_base64(
        "NotoSansDevanagari-VariableFont_wdth,wght.ttf"
    )

    selected_font = get_font_family(language_name)

    safe_disease_name = re.sub(
        r'[<>:"/\\|?*]+',
        "_",
        str(disease["disease_name"])
    )

    safe_disease_name = re.sub(
        r"\s+",
        "_",
        safe_disease_name.strip()
    )

    project_folder = os.path.dirname(
        os.path.abspath(__file__)
    )

    pdf_file = os.path.join(
        project_folder,
        f"plant_disease_pro_{safe_disease_name}.pdf"
    )

    title = html.escape("Plant Disease Pro Report")
    class_id = html.escape(str(disease["class_id"]))
    plant_name = html.escape(str(disease["plant_name"]))
    disease_name = html.escape(str(disease["disease_name"]))

    html_content = f"""
<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8">

<style>

@font-face {{
    font-family: NotoEnglish;
    src: url("data:font/ttf;base64,{english_font}") format("truetype");
    font-weight: 100 900;
}}

@font-face {{
    font-family: NotoBengali;
    src: url("data:font/ttf;base64,{bengali_font}") format("truetype");
    font-weight: 100 900;
}}

@font-face {{
    font-family: NotoHindi;
    src: url("data:font/ttf;base64,{hindi_font}") format("truetype");
    font-weight: 100 900;
}}

* {{
    box-sizing: border-box;
}}

html {{
    margin: 0;
    padding: 0;
}}

body {{
    margin: 0;
    padding: 0;
    background: #ffffff;
    color: #111111;
    font-family: "{selected_font}", sans-serif;
    font-size: 12pt;
    line-height: 1.8;
    text-align: left;
    direction: ltr;
    word-wrap: normal;
    overflow-wrap: break-word;
}}

@page {{
    size: A4;
    margin: 22mm 18mm 20mm 18mm;
}}

.report-title {{
    display: block;
    width: 100%;
    margin: 0 0 8px 0;
    padding: 0;
    text-align: center;
    font-size: 24pt;
    font-weight: bold;
    line-height: 1.4;
}}

.report-subtitle {{
    display: block;
    width: 100%;
    margin: 0 0 25px 0;
    padding: 0;
    text-align: center;
    font-size: 12pt;
    line-height: 1.7;
}}

.metadata {{
    display: block;
    width: 100%;
    margin: 0 0 22px 0;
    padding: 12px 16px;
    border: 1px solid #999999;
    font-size: 11pt;
    line-height: 1.8;
    text-align: left;
}}

#report-content {{
    display: block;
    width: 100%;
    margin: 0;
    padding: 0;
    text-align: left;
}}

#report-content p,
#report-content h2,
#report-content ul {{
    box-sizing: border-box;
    max-width: 100%;
}}

.body-text {{
    display: block;
    width: 100%;
    margin: 0 0 10px 0;
    padding: 0;
    text-align: left;
    text-indent: 0;
    font-size: 12pt;
    line-height: 1.9;
    word-spacing: normal;
    letter-spacing: normal;
}}

.section-heading {{
    display: block;
    width: 100%;
    margin: 22px 0 10px 0;
    padding: 0;
    text-align: left;
    text-indent: 0;
    font-size: 15pt;
    font-weight: bold;
    line-height: 1.7;
    page-break-after: avoid;
}}

.report-list {{
    display: block;
    width: 100%;
    margin: 0 0 12px 0;
    padding: 0 0 0 25px;
    text-align: left;
    list-style-type: disc;
}}

.report-list li {{
    display: list-item;
    margin: 0 0 6px 0;
    padding: 0;
    font-size: 12pt;
    line-height: 1.9;
    text-align: left;
}}

</style>
</head>

<body>

<div class="report-title">{title}</div>

<div class="report-subtitle">
AI-Based Plant Disease Analysis &amp; Management Guide
</div>

<div class="metadata">
<b>Class ID:</b> {class_id}<br>
<b>Plant:</b> {plant_name}<br>
<b>Disease:</b> {disease_name}<br>
<b>Report Type:</b> PRO
</div>

<div id="report-content">
"""

    report = clean_markdown(report)

    lines = report.splitlines()
    list_open = False

    heading_names = {
        "REPORT TITLE",
        "SUBTITLE",
        "EXECUTIVE SUMMARY",
        "DISEASE OVERVIEW",
        "IDENTIFICATION AND DIAGNOSIS",
        "KEY SYMPTOMS",
        "CAUSE OF THE DISEASE",
        "DISEASE SPREAD",
        "DISEASE DEVELOPMENT",
        "RISK FACTORS",
        "PREVENTION STRATEGY",
        "TREATMENT AND MANAGEMENT",
        "FARMER ACTION PLAN",
        "DO'S AND DON'TS",
        "COMMON MISTAKES",
        "MONITORING CHECKLIST",
        "SEVERITY ASSESSMENT",
        "WHEN TO SEEK EXPERT HELP",
        "DIAGNOSTIC LIMITATIONS",
        "PRO INSIGHT",
        "QUICK REFERENCE",
        "FINAL EXPERT SUMMARY"
    }

    for raw_line in lines:

        line = raw_line.strip()

        if not line:
            if list_open:
                html_content += "</ul>"
                list_open = False
            continue

        is_bullet = bool(
            re.match(r"^[-•*]\s+", line)
        )

        if is_bullet:

            if not list_open:
                html_content += '<ul class="report-list">'
                list_open = True

            bullet_text = re.sub(
                r"^[-•*]\s+",
                "",
                line
            )

            bullet_text = clean_markdown(bullet_text)
            bullet_text = html.escape(bullet_text)

            if bullet_text:
                html_content += f"<li>{bullet_text}</li>"

            continue

        if list_open:
            html_content += "</ul>"
            list_open = False

        line = clean_markdown(line)

        if not line:
            continue

        escaped_line = html.escape(line)

        is_numbered_heading = bool(
            re.match(
                r"^(?:\d+|[০-৯]+|[०-९]+)[.)]\s+",
                line
            )
        )

        heading_check = line.upper().strip()

        is_named_heading = any(
            heading_check.startswith(name)
            for name in heading_names
        )

        if is_numbered_heading or is_named_heading:

            html_content += (
                '<h2 class="section-heading">'
                f"{escaped_line}"
                "</h2>"
            )

        else:

            html_content += (
                '<p class="body-text">'
                f"{escaped_line}"
                "</p>"
            )

    if list_open:
        html_content += "</ul>"

    html_content += """
</div>

</body>
</html>
"""

    try:

        with sync_playwright() as p:

            browser = p.chromium.launch(headless=True)

            page = browser.new_page(
                viewport={
                    "width": 794,
                    "height": 1123
                }
            )

            page.set_content(
                html_content,
                wait_until="load"
            )

            page.evaluate("""
                async () => {
                    await document.fonts.ready;
                    return true;
                }
            """)

            page.pdf(
                path=pdf_file,
                format="A4",
                print_background=True,
                prefer_css_page_size=True
            )

            browser.close()

        return pdf_file

    except Exception as err:

        print("\nPDF creation error:", err)

        return None


api_key = os.environ.get("GEMINI_API_KEY")

if not api_key:
    print("ERROR: Gemini API key not found.")
    sys.exit()

client = genai.Client(api_key=api_key)

if len(sys.argv) < 2:
    print("ERROR: Predicted class_id is missing.")
    sys.exit()

class_id = sys.argv[1]

cursor = None
db = None

try:

    db = mysql.connector.connect(
        host="localhost",
        user="root",
        password="",
        database="plant_disease"
    )

    cursor = db.cursor(dictionary=True)

except mysql.connector.Error as err:

    print("MySQL connection error:", err)
    sys.exit()

query = """
SELECT
    class_id,
    plant_name,
    disease_name,
    description
FROM disease_classes
WHERE class_id = %s
LIMIT 1
"""

try:

    cursor.execute(query, (class_id,))
    disease = cursor.fetchone()

except mysql.connector.Error as err:

    print("Database query error:", err)
    close_database(cursor, db)
    sys.exit()

if disease is None:

    print("\nERROR: No disease information found.")
    print("Class ID searched:", class_id)

    close_database(cursor, db)
    sys.exit()

print("\n==============================")
print("DATABASE INFORMATION")
print("==============================")

print("Class ID:", disease["class_id"])
print("Plant:", disease["plant_name"])
print("Disease:", disease["disease_name"])
print("Description:", disease["description"])

select = input(
    "\nWant to change the language of the information? (y/n): "
).strip().lower()

language_name = "English"

if select == "y":

    language = input(
        "\nSelect Bengali or Hindi: "
    ).strip().lower()

    if language == "bengali":
        language_name = "Bengali"

    elif language == "hindi":
        language_name = "Hindi"

    else:
        print("Invalid language selection.")
        close_database(cursor, db)
        sys.exit()

    translation_prompt = f"""
Translate the following plant disease information into {language_name}.

Class ID:
{disease["class_id"]}

Plant Name:
{disease["plant_name"]}

Disease Name:
{disease["disease_name"]}

Description:
{disease["description"]}

Rules:

- Translate all four fields into {language_name}.
- Preserve the original Class ID value exactly.
- Use natural, grammatically correct language.
- Use simple language suitable for farmers.
- Do not use unnecessary English words.
- Do not use Markdown formatting.
- Do not use asterisks, hashtags, underscores, backticks, or decorative symbols.
- Do not insert unnecessary spaces inside words.
- Return only the four fields in the same order.
"""

    print(
        f"\nTranslating information into {language_name}..."
    )

    translation_success = False
    translated_information = ""

    for attempt in range(MAX_RETRIES):

        try:

            translation_response = client.models.generate_content(
                model="gemini-3.6-flash",
                contents=translation_prompt
            )

            translated_information = clean_markdown(
                translation_response.text
            )

            translation_success = True
            break

        except Exception as err:

            print("Gemini translation error:", err)

            if attempt < MAX_RETRIES - 1:

                wait_time = 5 * (attempt + 1)

                print(
                    f"Retrying in {wait_time} seconds..."
                )

                time.sleep(wait_time)

    if translation_success:

        print("\n==============================")
        print(f"{language_name.upper()} INFORMATION")
        print("==============================")
        print(translated_information)

    else:

        print("\nTranslation failed.")
        print("The report will continue.")

response = input(
    "\nDo you have the Pro subscription ? (y/n): "
).strip().lower()

if response != "y":

    print("\n===============================")
    print("Pro report generation cancelled.")
    print("===============================")

    close_database(cursor, db)
    print("\n===============================")
    print("\nTHANK YOU FOR USING THE APPLICATION")
    print("\n===============================")

    sys.exit()

print("\n==============================")
print("GENERATING PRO GEMINI REPORT...")
print("==============================")

prompt = f"""
You are an expert agricultural scientist,
plant pathologist, and professional technical
report writer.

Create a detailed and professional plant
disease information report.

The user selected this language:

{language_name}

LANGUAGE REQUIREMENTS:

- Generate the entire report in {language_name}.
- Use natural, grammatically correct language.
- Use correct spelling and sentence structure.
- Use simple language suitable for farmers.
- Avoid unnecessary mixing of languages.
- Do not use awkward machine-translated sentences.
- Use valid Unicode characters.
- Do not separate combining marks from their letters.
- Do not insert unnecessary spaces inside words.
- Do not use Markdown formatting.
- Do not use #, ##, ###, **, *, underscores, backticks, or decorative symbols.
- Do not use Markdown tables.
- Use plain numbered headings and plain bullet points.
- Use a hyphen followed by a space for bullet points.
- Do not add unnecessary indentation.

Keep these database values unchanged:

Class ID:
{disease["class_id"]}

Plant:
{disease["plant_name"]}

Disease:
{disease["disease_name"]}

Database Description:
{disease["description"]}

REPORT TITLE:
PLANT DISEASE PRO REPORT

SUBTITLE:
AI-Based Plant Disease Analysis & Management Guide

Include the following sections:

1. Executive Summary
2. Disease Overview
3. Identification and Diagnosis
4. Key Symptoms
5. Cause of the Disease
6. Disease Spread
7. Disease Development
8. Risk Factors
9. Prevention Strategy
10. Treatment and Management
11. Farmer Action Plan
12. Do's and Don'ts
13. Common Mistakes
14. Monitoring Checklist
15. Severity Assessment
16. When to Seek Expert Help
17. Diagnostic Limitations
18. Pro Insight
19. Quick Reference
20. Final Expert Summary

CONTENT REQUIREMENTS:

- Explain the disease clearly.
- Explain visible symptoms.
- Explain relevant causes.
- Explain disease transmission where known.
- Explain practical prevention methods.
- Explain treatment and management safely.
- Use bullet points where appropriate.
- Use numbered sections.
- Use clear headings.
- Avoid unnecessary repetition.
- Keep the writing professional.
- Keep the report suitable for an A4 PDF.

SAFETY REQUIREMENTS:

- Do not invent scientific facts.
- Do not invent disease statistics.
- Do not invent research papers.
- Do not invent citations.
- Do not invent pesticide dosages.
- Do not invent chemical concentrations.
- Do not provide unsupported treatment instructions.
- Recommend consulting local agricultural experts
  for chemical treatment decisions.

If reliable information is unavailable,
write an appropriate statement explaining
that professional confirmation is needed.

The report should be detailed enough to feel
like a genuine professional agricultural report.
"""

report = None

for attempt in range(MAX_RETRIES):

    try:

        print(
            f"\nGenerating Gemini report..."
            f" Attempt {attempt + 1}/{MAX_RETRIES}"
        )

        report_response = client.models.generate_content(
            model="gemini-3.6-flash",
            contents=prompt
        )

        report = clean_markdown(
            report_response.text
        )

        break

    except Exception as err:

        print("Gemini error:", err)

        if attempt < MAX_RETRIES - 1:

            wait_time = 5 * (attempt + 1)

            print(
                f"Retrying in {wait_time} seconds..."
            )

            time.sleep(wait_time)

        else:

            print("\nGemini is currently unavailable.")
            print("Please try the Pro report again later.")

            close_database(cursor, db)
            sys.exit()

if not report:

    print("\nERROR: Empty report received from Gemini.")

    close_database(cursor, db)
    sys.exit()

pdf_file = create_pdf(
    report,
    disease,
    language_name
)

if pdf_file is None:

    close_database(cursor, db)
    sys.exit()

print("\n==============================")
print("PDF CREATED SUCCESSFULLY!")
print("==============================")

print("\nPDF:", pdf_file)

close_database(cursor, db)

print("\n==============================")
print("THANK YOU FOR USING THE APPLICATION")
print("==============================")