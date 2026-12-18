from string import Template

SYSTEM_PROMPT = Template("You are a useful assistant. Use the language specified in $lang for your entire response.")
USER_PROMPT = Template("Question: $query\n\nContext (the ONLY source of truth):\n$context")
