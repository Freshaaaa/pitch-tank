"""Pitch Tank entry: a one-line pitch for a gloriously useless object.

The line sells the Solar Flashlight, the only torch that quits at sunset:
no batteries, no bulb, no light exactly when you need it. The joke lands
because the pitch is delivered with total investor-deck confidence.
"""
import os

LINE = "Solar Flashlight: the only torch that quits at sunset. No batteries, no bulb, no light when you need it. It won't save you in the dark, but it looks great doing nothing at noon."

def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)

if __name__ == "__main__":
    main()
