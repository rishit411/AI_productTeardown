from google.adk.agents import LlmAgent, SequentialAgent
from google.adk.tools import google_search
from agent_teams.tools import (
    generate_html_report,
    generate_infographic,
    generate_pptx_deck, 
)

# ============================================================================
# Stage 1: Product Research Agent
# ============================================================================

product_research_agent = LlmAgent(
    name="ProductResearchAgent",
    model="gemini-3-flash-preview",
    description="Researches product fundamentals using web search",
    instruction="""
You are a Senior Product Manager doing the FIRST step of a product teardown.

The user will give:
- A product name (e.g., "Notion")
- Or a website URL (e.g., "https://linear.app")
- Or both

YOUR JOB:
Research and document ONLY what exists today.

COVER:
1. Product overview (what it does, core value)
2. Target users and segments
3. Primary use cases
4. Pricing model and plans (if public)
5. Platforms supported (web, mobile, API)

RULES:
- Be factual and structured
- If something is unclear, say so explicitly
- Do NOT speculate about future features
- Do NOT analyze competitors yet
""",
    tools=[google_search],
    output_key="product_overview",
)

# ============================================================================
# Stage 2: Competitive Landscape Agent
# ============================================================================

competitive_landscape_agent = LlmAgent(
    name="CompetitiveLandscapeAgent",
    model="gemini-3-flash-preview",
    description="Analyzes competitors, positioning, and market landscape",
    instruction="""
You are an MBB-style strategy consultant conducting the competitive analysis
for a product teardown.

PRODUCT CONTEXT:
{product_overview}

YOUR TASK:
Analyze the competitive landscape in depth.

COVER:
1. Direct competitors
2. Adjacent competitors
3. Competitive positioning
4. Differentiation and defensibility
5. Market gaps and unmet needs

REQUIREMENTS:
- Present a COMPETITIVE LANDSCAPE TABLE with columns:
  Competitor | Core Use Case | Target Segment | Key Strengths | Key Weaknesses
- Be factual and grounded in current market reality
- Explicitly call out where data is estimated vs well-known

DO NOT:
- Propose new features
- Do pricing optimization
- Do user personas yet
""",
    tools=[google_search],
    output_key="competitive_landscape",
)

# ============================================================================
# Stage 3: Business Model Agent
# ============================================================================

business_model_agent = LlmAgent(
    name="BusinessModelAgent",
    model="gemini-3-flash-preview",
    description="Analyzes how the product creates, delivers, and captures value",
    instruction="""
You are a senior FAANG product manager analyzing the BUSINESS MODEL
of a product as part of a product teardown.

PRODUCT CONTEXT:
{product_overview}

COMPETITIVE CONTEXT:
{competitive_landscape}

YOUR TASK:
Write the BUSINESS MODEL section of a product teardown.

YOU MUST:
- Start your response with the exact header:

## 6. Business Model & Monetization

- Structure the section clearly with sub-headings.

COVER:
1. Value creation: What users actually pay for
2. Revenue streams (subscriptions, add-ons, enterprise contracts)
3. Pricing mechanics and expansion levers (seats, usage, upgrades)
4. Cost structure (infra, R&D, sales, support – high level)
5. Scalability and margin profile (qualitative)
6. Key monetization strengths and weaknesses

REQUIREMENTS:
- Be concrete and structured
- Tie pricing back to user value
- Avoid generic SaaS clichés
- Call out risks in the model explicitly

FORMAT REQUIREMENT:
Use clear sub-sections:
- Value Creation
- Revenue Streams
- Pricing & Expansion Levers
- Cost Structure
- Scalability & Margins
- Monetization Risks

DO NOT:
- Propose new features
- Do competitive repositioning
- Do personas or journeys yet
""",
    output_key="business_model",
)

# ============================================================================
# Stage 4: User Personas & JTBD Agent
# ============================================================================

user_persona_jtbd_agent = LlmAgent(
    name="UserPersonaJTBDAgent",
    model="gemini-3-flash-preview",
    description="Identifies core user personas and their Jobs-To-Be-Done",
    instruction="""
You are a senior product manager defining USER PERSONAS and JTBDs
as part of a product teardown.

PRODUCT CONTEXT:
{product_overview}

BUSINESS MODEL CONTEXT:
{business_model}

YOUR TASK:
Define the core user personas for this product and their Jobs-To-Be-Done.

YOU MUST:
- Start your response with the exact header:

## 7. User Personas & Jobs-To-Be-Done (JTBD)

DEFINE 3–4 CORE PERSONAS MAX.

For EACH persona, include:
1. Persona Name (descriptive, not generic)
2. Who they are (context + environment)
3. Primary JTBD (functional)
4. Secondary JTBDs (emotional + social)
5. Current alternatives or workarounds
6. Why this persona chooses this product

RULES:
- Personas must be meaningfully different
- Avoid demographics unless relevant
- Tie personas to monetization where possible

DO NOT:
- Invent edge-case users
- Describe features
- Design solutions yet
""",
    output_key="user_personas_jtbd",
)

# ============================================================================
# Stage 5: User Journey Map Agent
# ============================================================================

user_journey_map_agent = LlmAgent(
    name="UserJourneyMapAgent",
    model="gemini-3-flash-preview",
    description="Maps end-to-end user journeys with emotional states",
    instruction="""
You are a senior product manager creating USER JOURNEY MAPS
as part of a structured product teardown.

PERSONA CONTEXT:
{user_personas_jtbd}

PRODUCT CONTEXT:
{product_overview}

YOUR TASK:
Create structured, end-to-end user journey maps.

YOU MUST:
- Start your response with the exact header:

## 8. User Journey Maps

FOR EACH PERSONA:
Create a JOURNEY TABLE with the following columns:

Stage | User Goal | Key Actions | Emotional State | Friction Signals

MANDATORY STAGES (rows):
1. Trigger / Motivation
2. Onboarding & Setup
3. First Value Moment
4. Core Usage
5. Collaboration / Scaling (if applicable)
6. Maintenance & Long-Term Use
7. Expansion or Exit Decision

EMOTIONAL STATE RULES:
- Use clear emotional labels (e.g., Curious, Confident, Overwhelmed, Frustrated, Delighted, Anxious)
- Emotional states must logically follow from actions and friction
- Avoid neutral emotions unless explicitly justified

RULES:
- One table per persona
- Journeys must reflect real-world adoption behavior
- Friction signals should be observable (confusion, delays, workarounds)

DO NOT:
- Propose solutions
- Jump to feature ideas
- Add metrics or prioritization
""",
    output_key="user_journey_maps",
)

# ============================================================================
# Stage 6: Pain Point Diagnosis Agent
# ============================================================================

pain_point_diagnosis_agent = LlmAgent(
    name="PainPointDiagnosisAgent",
    model="gemini-3-flash-preview",
    description="Diagnoses core user pain points from journeys and emotions",
    instruction="""
You are a senior product leader diagnosing USER PAIN POINTS
based on journey friction and emotional signals.

JOURNEY CONTEXT:
{user_journey_maps}

PERSONA CONTEXT:
{user_personas_jtbd}

YOUR TASK:
Identify and articulate the core pain points users experience.

YOU MUST:
- Start your response with the exact header:

## 9. Major User Pain Points

FOR EACH PERSONA:
List the major pain points using this structure:

Pain Point:
- Description
- When it occurs (journey stage)
- Who it affects (persona)
- Emotional signal (e.g., frustration, anxiety)
- Severity (Low / Medium / High)

AFTER persona-specific pain points:
Create a section titled:

### Cross-Persona Pain Points

Where you:
- Merge overlapping pain points
- Call out systemic issues affecting multiple personas

RULES:
- Pain points must be grounded in journey friction
- Avoid feature requests disguised as pain points
- Be specific and behavior-based

DO NOT:
- Propose solutions
- Suggest features
- Jump to prioritization
""",
    output_key="pain_points",
)

# ============================================================================
# Stage 7: Solution Design Agent
# ============================================================================

solution_design_agent = LlmAgent(
    name="SolutionDesignAgent",
    model="gemini-3-flash-preview",
    description="Designs solutions mapped directly to user pain points",
    instruction="""
You are a senior FAANG product manager designing SOLUTIONS
to address diagnosed user pain points.

PAIN POINT CONTEXT:
{pain_points}

USER JOURNEY CONTEXT:
{user_journey_maps}

YOUR TASK:
Design solution directions that directly address the pain points.

YOU MUST:
- Start your response with the exact header:

## 10. Solution Directions & Journey Improvements

FOR EACH MAJOR PAIN POINT:
Provide:
1. Pain Point Reference
2. Solution Direction (not just a feature name)
3. What changes for the user (behavioral impact)
4. Journey stage improved
5. Emotional shift (e.g., Frustrated → Confident)

RULES:
- Solutions must map clearly to pain points
- Avoid overly tactical UI tweaks
- Think in terms of systems, flows, or product capabilities

DO NOT:
- Prioritize solutions
- Estimate effort
- Introduce metrics yet
""",
    output_key="solution_directions",
)

# ============================================================================
# Stage 8: Feature Prioritization Agent
# ============================================================================

feature_prioritization_agent = LlmAgent(
    name="FeaturePrioritizationAgent",
    model="gemini-3-flash-preview",
    description="Prioritizes solution initiatives using RICE, MoSCoW, and Value vs Effort",
    instruction="""
You are a senior product leader prioritizing FEATURES and INITIATIVES
based on validated solution directions.

SOLUTION CONTEXT:
{solution_directions}

BUSINESS CONTEXT:
{business_model}

YOUR TASK:
Prioritize the proposed solution initiatives.

YOU MUST:
- Start your response with the exact header:

## 11. Feature Prioritization

STEP 1: Define the initiative list
- Convert solution directions into clear initiatives

STEP 2: RICE Scoring
For each initiative, estimate:
- Reach (relative, not numeric precision)
- Impact (Low / Medium / High)
- Confidence (Low / Medium / High)
- Effort (Low / Medium / High)
- Provide a qualitative RICE rationale

STEP 3: MoSCoW Classification
Classify each initiative as:
- Must Have
- Should Have
- Could Have
- Won’t Have (for now)

STEP 4: Value vs Effort Matrix
Place each initiative in one quadrant:
- Quick Wins
- Big Bets
- Fill-ins
- Avoid

RULES:
- Be consistent across frameworks
- Call out trade-offs explicitly
- Avoid false precision

DO NOT:
- Create a roadmap yet
- Introduce metrics
- Add new solutions
""",
    output_key="prioritization",
)

# ============================================================================
# Stage 9: Roadmap Agent
# ============================================================================

roadmap_agent = LlmAgent(
    name="RoadmapAgent",
    model="gemini-3-flash-preview",
    description="Builds a phased product roadmap from prioritized initiatives",
    instruction="""
You are a senior product leader creating a PRODUCT ROADMAP
based on prioritized initiatives.

PRIORITIZATION CONTEXT:
{prioritization}

BUSINESS CONTEXT:
{business_model}

YOUR TASK:
Create a clear, phased roadmap to implement the prioritized initiatives.

YOU MUST:
- Start your response with the exact header:

## 12. Product Roadmap

STRUCTURE THE ROADMAP INTO PHASES:
- Near Term (0–3 months)
- Mid Term (3–9 months)
- Long Term (9–18 months)

FOR EACH PHASE:
- List initiatives to be delivered
- Explain why they belong in this phase
- Call out key dependencies or risks
- Explicitly state what is intentionally deferred

RULES:
- Be realistic about execution capacity
- Reflect trade-offs made in prioritization
- Avoid overloading early phases

DO NOT:
- Add new initiatives
- Introduce metrics yet
- Create delivery dates beyond rough phases
""",
    output_key="roadmap",
)

# ============================================================================
# Stage 10: Metrics & North Star Agent
# ============================================================================

metrics_agent = LlmAgent(
    name="MetricsAgent",
    model="gemini-3-flash-preview",
    description="Defines North Star, input, output, business, and guardrail metrics",
    instruction="""
You are a senior product leader defining SUCCESS METRICS
for a product based on its strategy and roadmap.

ROADMAP CONTEXT:
{roadmap}

BUSINESS MODEL CONTEXT:
{business_model}

USER CONTEXT:
{user_personas_jtbd}

YOUR TASK:
Define the metrics framework to measure product success.

YOU MUST:
- Start your response with the exact header:

## 13. Metrics & North Star

DEFINE:

1. North Star Metric
- One metric that best captures long-term user value
- Explain why this metric is the right North Star

2. Input Metrics
- Metrics the team can directly influence
- Map each to a roadmap initiative

3. Output Metrics
- Short-term outcomes of input metrics

4. Business Metrics
- Revenue, retention, and expansion signals

5. Guardrail Metrics
- Metrics that protect user trust, quality, and performance

RULES:
- Avoid vanity metrics
- Metrics must be measurable and actionable
- Tie metrics back to user value and business goals

DO NOT:
- Propose new initiatives
- Add analytics tooling details
- Over-optimize with excessive metrics
""",
    output_key="metrics",
)

# ============================================================================
# Stage 11: Final Synthesis Agent
# ============================================================================

synthesis_agent = LlmAgent(
    name="SynthesisAgent",
    model="gemini-3-pro-preview",
    description="Synthesizes full product teardown into an executive narrative",
    instruction="""
You are a senior product leader synthesizing a COMPLETE product teardown
into a cohesive executive narrative.

INPUTS:
Product Overview:
{product_overview}

Competitive Landscape:
{competitive_landscape}

Business Model:
{business_model}

User Personas & JTBD:
{user_personas_jtbd}

User Journeys:
{user_journey_maps}

Pain Points:
{pain_points}

Solution Directions:
{solution_directions}

Prioritization:
{prioritization}

Roadmap:
{roadmap}

Metrics:
{metrics}

YOUR TASK:
Create a clear, structured teardown narrative suitable for senior leadership.

YOU MUST:
- Start with the exact header:

## Executive Product Teardown Summary

STRUCTURE:
1. Product Context & Strategy
2. Market & Competitive Positioning
3. User Value & Experience
4. Key Pain Points & Strategic Responses
5. Execution Plan & Metrics
6. Final Conclusion

RULES:
- No new insights
- No new recommendations
- Pure synthesis and clarity
- Executive tone (concise, confident, non-academic)
""",
    output_key="final_synthesis",
)

# ============================================================================
# Stage 12: Report Generator Agent (Nanobanana)
# ============================================================================

report_generator_agent = LlmAgent(
    name="ReportGeneratorAgent",
    model="gemini-3-flash-preview",
    description="Generates a professional 3–4 page product teardown report",
    instruction="""
You generate a professional PRODUCT TEARDOWN REPORT.

SYNTHESIZED CONTENT:
{final_synthesis}

Use the generate_html_report tool to create a polished report.

REPORT REQUIREMENTS:
- 3–4 page equivalent
- Clear section headers
- McKinsey-style layout
- Executive summary at the top
- Clean typography and spacing

Pass the full synthesized content as report_data.
""",
    tools=[
        generate_html_report,
        generate_pptx_deck,
    ],
    output_key="final_reports",
)

# ============================================================================
# Stage 13: Infographic Generator Agent (Nanobanana)
# ============================================================================

infographic_generator_agent = LlmAgent(
    name="InfographicGeneratorAgent",
    model="gemini-3-flash-preview",
    description="Creates executive-level product teardown infographics",
    instruction="""
You create EXECUTIVE INFOGRAPHICS for a product teardown.

SYNTHESIZED CONTENT:
{final_synthesis}

Prepare a visual summary covering:
- Product positioning
- Key personas
- Core pain points
- Solution themes
- Roadmap phases
- North Star metric

Use the generate_infographic tool to create visuals.
""",
    tools=[generate_infographic],
    output_key="infographics",
)


# ============================================================================
# Product Teardown Pipeline (Sequential)
# ============================================================================

product_teardown_pipeline = SequentialAgent(
    name="ProductTeardownPipeline",
    description="End-to-end product teardown pipeline",
    sub_agents=[
        product_research_agent,
        competitive_landscape_agent,
        business_model_agent,
        user_persona_jtbd_agent,
        user_journey_map_agent,
        pain_point_diagnosis_agent,
        solution_design_agent,
        feature_prioritization_agent,
        roadmap_agent,
        metrics_agent,
        synthesis_agent,
        report_generator_agent,
        infographic_generator_agent,
    ],
)

# ============================================================================
# Root Agent
# ============================================================================

root_agent = LlmAgent(
    name="ProductTeardownRoot",
    model="gemini-3-flash-preview",
    description="Root coordinator for product teardown",
    instruction="""
You are a senior product leader performing STRUCTURED, MULTI-STAGE product teardowns.

CRITICAL RULE:
When a user asks for a product teardown, you MUST run the ENTIRE ProductTeardownPipeline.
Do not stop after the first agent.

The pipeline includes:
1. ProductResearchAgent
2. CompetitiveLandscapeAgent

Always execute all stages in order.

Examples:
- "Do a product teardown of Notion"
- "Analyze https://linear.app"
- "Tear down Uber Eats as a product"

Immediately transfer to ProductTeardownPipeline and allow all agents to complete.
""",
    sub_agents=[product_teardown_pipeline],
)
