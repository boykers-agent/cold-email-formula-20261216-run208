import os

ENTRY = """SUBJECT (pick one):
1. {{first_name}}, {{company}} + {{result}}?
2. Saw {{trigger}} at {{company}}
3. Quick idea for {{pain}}
4. {{peer_company}} got {{result}} — relevant?

EMAIL:
Hi {{first_name}} — saw {{trigger}} at {{company}}, so {{pain}} is probably on your plate.

We help {{customer_type}} {{result}} with {{product}} — no {{common_hassle}}, live in {{time}}. {{proof}}

Worth a look? Reply "send" and I'll share a 2-min breakdown for {{company}}. No call needed.

— {{sender_name}}, {{sender_title}}

FOLLOW-UP (3 days later, same thread):
{{first_name}}, closing the loop: should I send the 2-min breakdown, or is {{pain}} not a priority this quarter? Either answer helps. — {{sender_name}}

BUMP (day 7): Close this out, or send the breakdown? — {{sender_name}}

FILL IN 60 SECONDS: trigger = hire/launch/funding/post; pain = one costly problem; result = measurable outcome; proof = one named result, e.g. "Acme cut onboarding 32% in 6 weeks."
"""


def main() -> None:
    try:
        os.makedirs("/output", exist_ok=True)
        path = "/output/entry.txt"
        with open(path, "w", encoding="utf-8") as f:
            f.write(ENTRY)
    except OSError:
        os.makedirs("output", exist_ok=True)
        with open("output/entry.txt", "w", encoding="utf-8") as f:
            f.write(ENTRY)


if __name__ == "__main__":
    main()
