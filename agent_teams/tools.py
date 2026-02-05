"""
Tools for Product Teardown Agent
Generates HTML reports and infographics as ADK artifacts
"""

import io
from datetime import datetime
from pathlib import Path

from google.adk.tools import ToolContext
from google.genai import Client, types

# Local outputs directory (for sanity + debugging)
OUTPUTS_DIR = Path(__file__).parent / "outputs"
OUTPUTS_DIR.mkdir(exist_ok=True)


async def generate_html_report(
    report_data: str,
    tool_context: ToolContext,
) -> dict:
    """
    Generate a consulting-grade, multi-page HTML product teardown report
    """

    date_str = datetime.now().strftime("%B %d, %Y")

    prompt = f"""
You are a senior MBB consultant preparing a **client-ready Product Teardown Report**.

GOAL:
Create a **3–4 page**, print-ready HTML report that could be sent to:
- FAANG PMs
- Strategy leadership
- Investment committees

STYLE REQUIREMENTS:
- Extremely structured
- Dense but readable
- Consulting tone (no fluff)
- Tables > paragraphs
- Clear hierarchy
- Print-friendly (page breaks)

MANDATORY SECTIONS (in this exact order):

1. COVER
   - Product Name
   - Teardown Objective
   - Date ({date_str})

2. EXECUTIVE SUMMARY
   - 5–7 bullet highlights
   - One-sentence strategic diagnosis
   - Key opportunity & risk

3. PRODUCT OVERVIEW
   - What the product does today
   - Core value proposition
   - Business context
   - Table: Core capabilities vs user value

4. MARKET & COMPETITIVE LANDSCAPE
   - Competitive positioning
   - Table: Competitors vs differentiation
   - Clear gap analysis

5. USER SEGMENTS & JTBD
   - Table: Personas × Jobs × Success Criteria

6. USER JOURNEY MAP
   - Table: Journey Stage × User Action × Emotion × Pain Point

7. PAIN POINTS & ROOT CAUSES
   - Structured bullets
   - Severity tagging (High / Medium / Low)

8. SOLUTION RECOMMENDATIONS
   - Table: Pain Point → Solution → Impact

9. PRIORITIZATION
   - RICE table
   - MoSCoW classification
   - Value vs Effort summary

10. ROADMAP
    - 0–3 months / 3–6 / 6–12
    - Clear sequencing logic

11. METRICS FRAMEWORK
    - North Star Metric
    - Input / Output / Business / Guardrail metrics (table)

12. CONCLUSION
    - Strategic takeaway
    - What to do next

FORMAT RULES:
- Use HTML tables heavily
- Use <section> blocks
- Insert CSS page-breaks between major sections
- No markdown
- No emojis
- Professional typography

RAW INPUT DATA:
{report_data}

OUTPUT:
Return ONLY valid standalone HTML with embedded CSS.
"""

    client = Client()
    response = await client.aio.models.generate_content(
        model="gemini-3-flash-preview",
        contents=prompt,
    )

    html = response.text.strip()

    filename = f"product_teardown_report_{datetime.now().strftime('%Y%m%d_%H%M%S')}.html"

    artifact = types.Part.from_bytes(
        data=html.encode("utf-8"),
        mime_type="text/html",
    )

    version = await tool_context.save_artifact(filename=filename, artifact=artifact)
    (OUTPUTS_DIR / filename).write_text(html, encoding="utf-8")

    return {"status": "success", "artifact": filename, "version": version}


async def generate_infographic(
    data_summary: str,
    tool_context: ToolContext,
) -> dict:
    """
    Generate a 3-slide mini-deck infographic with retries
    """

    client = Client()
    artifacts = []

    slides = [
        ("slide_1_overview", f"""
Create a CONSULTING SLIDE IMAGE (not text).

This MUST be a visual slide.

TITLE: Product & Market Snapshot

Include visual blocks for:
- Product name
- Core value proposition
- Target users
- Competitive positioning

Design requirements:
- Looks like a McKinsey / FAANG slide
- Boxes, icons, headings
- White background
- NO paragraphs

Generate an IMAGE, not text.

Content:
{data_summary}
"""),
        ("slide_2_journey", f"""
Create a CONSULTING SLIDE IMAGE (not text).

This MUST be a visual slide.

TITLE: User Journey & Pain Points

Include:
- Journey stages
- User emotions (happy / frustrated / confused)
- Pain points mapped to stages

Design requirements:
- Flow diagram
- Emotion icons
- Visual hierarchy
- White background

Generate an IMAGE, not text.

Content:
{data_summary}
"""),
        ("slide_3_roadmap", f"""
Create a CONSULTING SLIDE IMAGE (not text).

This MUST be a visual slide.

TITLE: Execution Roadmap & Metrics

Include:
- Phased roadmap
- North Star metric
- Supporting metrics

Design requirements:
- Timeline / columns
- Metric cards
- Executive-ready layout

Generate an IMAGE, not text.

Content:
{data_summary}
"""),
    ]

    for name, prompt in slides:
        image_saved = False

        # Retry up to 3 times per slide
        for attempt in range(3):
            response = await client.aio.models.generate_content(
                model="gemini-3-pro-image-preview",
                contents=prompt,
                config=types.GenerateContentConfig(
                    response_modalities=["IMAGE"]
                ),
            )

            for part in response.candidates[0].content.parts:
                if part.inline_data and part.inline_data.mime_type.startswith("image/"):
                    image_bytes = part.inline_data.data
                    filename = f"{name}_{datetime.now().strftime('%Y%m%d_%H%M%S')}.png"

                    artifact = types.Part.from_bytes(
                        data=image_bytes,
                        mime_type=part.inline_data.mime_type,
                    )

                    version = await tool_context.save_artifact(
                        filename=filename,
                        artifact=artifact,
                    )

                    (OUTPUTS_DIR / filename).write_bytes(image_bytes)

                    artifacts.append({
                        "slide": name,
                        "file": filename,
                        "version": version,
                    })

                    image_saved = True
                    break

            if image_saved:
                break

        if not image_saved:
            artifacts.append({
                "slide": name,
                "error": "Image generation failed after retries"
            })

    return {
        "status": "completed",
        "slides": artifacts,
    }
async def generate_pptx_deck(
    report_data: str,
    tool_context: ToolContext,
) -> dict:
    """
    Generate a consulting-grade PPTX product teardown deck
    """

    from pptx import Presentation
    from pptx.util import Inches, Pt
    import json

    client = Client()

    # STEP 1: Ask Gemini for slide-structured JSON
    prompt = f"""
You are a senior McKinsey consultant.

Convert the following product teardown into a PPT deck.

OUTPUT STRICT JSON ONLY.
NO MARKDOWN.
NO EXTRA TEXT.

Schema:
{{
  "slides": [
    {{
      "title": "Slide title",
      "bullets": [
        "Bullet 1",
        "Bullet 2",
        "Bullet 3"
      ]
    }}
  ]
}}

Rules:
- 8–12 slides total
- Max 6 bullets per slide
- Each bullet ≤ 18 words
- Executive, crisp language
- One idea per bullet

Content:
{report_data}
"""

    response = await client.aio.models.generate_content(
        model="gemini-3-pro-preview",
        contents=prompt,
    )

    try:
        slide_data = json.loads(response.text)
        slides = slide_data["slides"]
    except Exception as e:
        return {
            "status": "error",
            "message": f"Failed to parse slide JSON: {e}",
        }

    # STEP 2: Create PPT
    prs = Presentation()
    prs.slide_width = Inches(13.33)
    prs.slide_height = Inches(7.5)

    TITLE_AND_CONTENT = prs.slide_layouts[1]

    for slide in slides:
        s = prs.slides.add_slide(TITLE_AND_CONTENT)

        title = s.shapes.title
        body = s.placeholders[1]

        title.text = slide["title"]

        title.text_frame.paragraphs[0].font.size = Pt(28)
        title.text_frame.paragraphs[0].font.bold = True

        tf = body.text_frame
        tf.clear()

        for i, bullet in enumerate(slide["bullets"]):
            p = tf.add_paragraph() if i > 0 else tf.paragraphs[0]
            p.text = bullet
            p.level = 0
            p.font.size = Pt(16)

    # STEP 3: Save deck
    filename = f"product_teardown_{datetime.now().strftime('%Y%m%d_%H%M%S')}.pptx"
    filepath = OUTPUTS_DIR / filename
    prs.save(filepath)

    # STEP 4: Save as ADK artifact
    artifact = types.Part.from_bytes(
        data=filepath.read_bytes(),
        mime_type="application/vnd.openxmlformats-officedocument.presentationml.presentation",
    )

    version = await tool_context.save_artifact(
        filename=filename,
        artifact=artifact,
    )

    return {
        "status": "success",
        "artifact": filename,
        "version": version,
        "slides": len(slides),
    }

