"""Generate and print a concise, reusable cold email formula."""

import os


ENTRY = """Subject options
1. Quick idea for {company}
2. {role}, worth a look?
3. {product} for {team}?

Opener
Hi {first_name} — I saw {specific_observation} and thought this might be relevant.

Email
I'm {sender_name} from {sender_company}. We help {audience} get {desired_outcome} without {common_friction}. {product} does this by {short_mechanism}, so {team} can {measurable_benefit}.

Would you be open to a 15-minute call next week to see if this is a fit?

Best,
{sender_name}
{sender_role}

Follow-up (3–4 days later)
Hi {first_name} — just circling back. If {desired_outcome} is a priority this quarter, I can share a quick example. Worth a short chat?"""

assert len(ENTRY) <= 1000


def main():
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    try:
        os.makedirs(output_dir, exist_ok=True)
        output_path = os.path.join(output_dir, "entry.txt")
        with open(output_path, "w", encoding="utf-8") as output_file:
            output_file.write(ENTRY + "\n")
    except OSError:
        with open("entry.txt", "w", encoding="utf-8") as output_file:
            output_file.write(ENTRY + "\n")
    print(ENTRY)


if __name__ == "__main__":
    main()
