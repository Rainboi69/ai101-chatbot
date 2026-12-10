\## Pattern-matching chatbot



A very simple support bot that replies based on keywords.



Run it with `python3 chatbot.py` and type `quit` to exit.



Keywords: `password`, `refund`, `shipping`, `cancel`



Known limits:

\- Ignores negation ("I don't need a refund" still gets the refund reply)

\- Reacts to a keyword even when the request is about something else

\- Misses typos like "refun"

