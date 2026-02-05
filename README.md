🧠 Product Teardown Agent (Multi-Agent, ADK-Powered)

A production-grade, multi-agent system for conducting MBB-level product teardowns and generating FAANG-quality deliverables.

This project uses Google ADK + Gemini models to orchestrate a team of specialized agents that collaboratively research, analyze, synthesize, and generate executive-ready artifacts including:

A 3–4 page consulting-style HTML report

A fully editable PPTX deck

Supporting executive infographics

Transparent agent-level traces via ADK Web UI

This is not a chatbot.
This is a repeatable product strategy workflow.

✨ What This System Does

Given a product name (e.g. Notion, Figma, Stripe), the system:

Breaks down the product from first principles

Analyzes competitors, users, and market context

Maps user journeys with emotional states

Identifies real pain points and root causes

Designs solutions and prioritizes them using PM frameworks

Produces boardroom-ready outputs automatically

All of this happens through a clearly defined multi-agent pipeline, not a single monolithic prompt.

🧩 Agent Architecture

The system is built using Google ADK’s SequentialAgent pattern.

Core Agent Stages
Stage	Agent	Responsibility
1	Product Research Agent	Product overview, pricing, current capabilities
2	Competitive Landscape Agent	Market landscape, competitors, differentiation
3	Business Model Agent	Value creation, revenue streams, cost structure
4	Persona & JTBD Agent	User personas and jobs-to-be-done
5	User Journey Map Agent	Journey stages with emotional states
6	Pain Points Agent	Core pain points and root causes
7	Solution Design Agent	Solutions mapped to pain points
8	Prioritization Agent	RICE, MoSCoW, Value vs Effort
9	Roadmap Agent	Phased execution roadmap
10	Metrics Agent	North Star, input/output/guardrail metrics
11	Final Synthesis Agent	Canonical structured teardown
12	Report Generator Agent	HTML report + PPTX deck
13	Infographic Generator Agent	Executive visual summaries

Each agent has a clear role, persona, and output, making the system explainable and extensible.

📄 Outputs Generated
1️⃣ Consulting-Grade HTML Report

~3–4 page equivalent

McKinsey-style structure

Heavy use of tables and clear sections

Printable and exportable

2️⃣ Editable PPTX Deck

8–12 slides

Executive-ready titles and bullets

Fully editable in PowerPoint / Keynote / Google Slides

Designed for leadership or interview presentation

3️⃣ Executive Infographics

Multi-slide visual summaries

Product positioning, journey, roadmap, metrics

Useful for quick reviews and sharing

All outputs are saved as ADK Artifacts and can be downloaded directly from the UI.

🖥️ ADK Web UI (Transparency by Design)

This project is designed to run via ADK Web, allowing you to:

See which agent is currently running

Inspect intermediate outputs

Debug or extend individual stages

Maintain full visibility into the reasoning pipeline

⚙️ Tech Stack

Google ADK – Agent orchestration & Web UI

Gemini Models

gemini-3-flash-preview (fast synthesis & reports)

gemini-3-pro-preview (deep reasoning)

gemini-3-pro-image-preview (visuals)

python-pptx – PPTX generation

HTML + CSS – Report rendering

Python 3.11

No OpenAI APIs.
No third-party LLM dependencies.

🚀 How to Run
1️⃣ Set up environment
python -m venv venv
source venv/bin/activate
pip install -r requirements.txt

2️⃣ Set API key
export GOOGLE_API_KEY=your_api_key_here

3️⃣ Launch ADK Web
adk web .


Open the browser, select agent_teams, and start a new session.

🧪 Example Prompt
Do a complete product teardown of Notion


Within minutes, you’ll have:

A structured teardown

A downloadable HTML report

A real PPTX deck

Supporting infographics

🎯 Who This Is For

Product Managers (PM, Senior PM, Group PM)

Strategy & Consulting candidates

Founders doing competitive analysis

VC / PE / CorpDev analysts

Anyone who wants structured thinking, not AI fluff

🔮 Possible Extensions

Branded PPT themes

Comparison teardowns (Product A vs Product B)

PDF exporter agent

Category-specific teardown templates (B2B SaaS, Consumer, DevTools)

Batch teardowns

📌 Final Note

This project is intentionally opinionated.

It prioritizes:

Structured thinking over verbosity

Clear agent boundaries over monolith prompts

Executive-grade outputs over “AI demos”

If you’re tired of AI tools that sound smart but produce nothing usable, this system exists for you.