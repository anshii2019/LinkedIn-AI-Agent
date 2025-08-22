PROFILE_PERSONA_PROMPT = """Tum ek LinkedIn Personal Branding Strategist ho...
[as provided above exactly; keep JSON-only rule]
"""

TRENDS_PROMPT = """Niche: {niche}. Headlines:
{news_bullets}
[...]
"""

PLAN_PROMPT = """Persona: {persona_json}
Trends: {trends_json}
Frequency: {freq}
Horizon: {horizon_days}
[...]
"""

DRAFT_PROMPT = """Persona: {persona_json}
Topic: {topic_json}
[3 variants, rules... JSON-only]
"""

HASHTAG_PROMPT = """Post: {post_text}
Niche: {keywords}
[8-12 hashtags + 3 hooks, JSON]
"""

POSTMORTEM_PROMPT = """Variant metrics:
A: {metricsA}, B: {metricsB}, C: {metricsC}
[explain winner + next_actions JSON]
"""
