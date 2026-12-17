"""Cold email formula bounty entry for make.fun."""

ENTRY = """Subject options
1. Quick idea for {company}
2. {pain_point} at {company}?
3. Worth a chat, {first_name}?

Opener
Hi {first_name} — saw {company} is {recent_trigger}. {personal_detail}. That made me think of {product_name}.

Email
{first_name}, we help {company} {achieve_outcome} with {product_name}. Instead of {current_workaround}, you get {key_benefit}—without {common_objection}. Open to a 15-minute call this week?

Follow-up
Hi {first_name}, following up on my note about {key_benefit}. Is this worth a quick conversation, or should I check back next quarter?"""

import os

assert len(ENTRY) <= 1000


def main():
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    try:
        os.makedirs(output_dir, exist_ok=True)
        with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as output_file:
            output_file.write(ENTRY + "\n")
    except OSError:
        with open("entry.txt", "w", encoding="utf-8") as output_file:
            output_file.write(ENTRY + "\n")
    print(ENTRY)


if __name__ == "__main__":
    main()
