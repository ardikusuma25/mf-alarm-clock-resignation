# Your Alarm Clock's Resignation Letter, In One Line (make.fun)
# Gate: /output/entry.txt is UTF-8 text of 1 to 199 characters.
# Judge brief: the line must work as a real resignation - a grievance, a
# last day or a handover note - in the clock's own voice, the humour coming
# from how seriously the clock takes its job. Conviction first, then comic
# timing, originality, economy.
# Draft basis: 1,460 snoozes is four years of daily betrayal, counted the
# way a diligent clock would count them; the handover goes to the phone,
# the other alarm the owner ignores.

import os

ENTRY = "Effective Friday I resign: after 1,460 snoozes I am no longer a clock but a suggestion box - my duties pass to the phone you also ignore."


def write_entry(text, out_dir="/output"):
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(text)


def main():
    write_entry(ENTRY)
    print(f"wrote entry.txt ({len(ENTRY)} chars)")


if __name__ == "__main__":
    main()
