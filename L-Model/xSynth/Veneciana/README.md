# Veneciana · xSynth

![Decimal seeds from 0 to 100](Veneciana-mini.gif)

[Small GIF · 14,708 bytes](Veneciana-14K.gif) · [Local tester source](index.html)

Download index.html and open it locally. Try 9 → 10, 009 → 010, or hex 0f → 10. The player maps 25 phase inputs to a pentatonic MIDI sequence. The browser uses a floating-point preview at reduced resolution. The reference renderer accepts text of 1–25 UTF-8 bytes.

From the bMind repository root, render two reference seeds into new folders.

    python3 L-Model/xSynth --text '9' --out /tmp/flower-9
    python3 L-Model/xSynth --text '10' --out /tmp/flower-10

The five petals are a parameter. The largest jumps in this sweep track decimal carries. Repeated inputs like 1 and 11 produce identical modulations.
