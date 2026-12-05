"""Seven-Day Desk-Break Plan entry.

Writes a seven-day desk-break plan to /output/entry.txt: one routine
per day, five minutes or less, no equipment, each day ending with a
30-second breathing reset.
"""

PLAN_HEAD = """7-Day Desk-Break Plan: 5 minutes a day, no equipment. Go slowly; stop if it hurts, and end each day with 30s of slow breathing, in 4, out 6.
Mon, mid-morning: neck stretch, ear to shoulder, 15s a side; shoulder rolls x8 each way; squeeze shoulder blades, 5s x5.
Tue, mid-afternoon: look 6 metres away 20s, blink slowly x10; sit tall, chin tucks, hold 5s x6; wrist circles x8.
Wed, mid-morning: seated twist, hold 20s a side; hug knees to chest, 15s each; stand, reach up, fold forward loosely 20s.
"""

PLAN_TAIL = """Thu, mid-afternoon: standing calf raises x12; seated leg extensions, hold 5s, x6 each; ankle circles x8 each way.
Fri, mid-morning: hands clasped behind back, open chest, 20s x2; forearm stretch 15s a side; shake out hands 10s.
Sat, late morning: cross-body shoulder stretch, 20s an arm; seated figure-4 hip stretch, 30s a side; rest closed eyes under palms, 30s.
Sun, late morning: slow neck half-circles x4; standing side bends, 15s a side; gaze at the farthest view, 1 minute."""

ENTRY_TEXT = PLAN_HEAD + PLAN_TAIL


def main() -> None:
    import os

    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(ENTRY_TEXT)


if __name__ == "__main__":
    main()

