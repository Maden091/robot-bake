[![make.fun · u-bryanphan-one-image-a-friendly-robot-trying-to-bake-febbcbef](https://make.fun/badge/u-bryanphan-one-image-a-friendly-robot-trying-to-bake-febbcbef.svg)](https://make.fun/bounty/u-bryanphan-one-image-a-friendly-robot-trying-to-bake-febbcbef?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-one-image-a-friendly-robot-trying-to-bake-febbcbef)
[![rank](https://make.fun/badge/u-bryanphan-one-image-a-friendly-robot-trying-to-bake-febbcbef/Maden091/robot-bake/rank.svg)](https://make.fun/bounty/u-bryanphan-one-image-a-friendly-robot-trying-to-bake-febbcbef/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-one-image-a-friendly-robot-trying-to-bake-febbcbef)
[![reward](https://make.fun/badge/u-bryanphan-one-image-a-friendly-robot-trying-to-bake-febbcbef/Maden091/robot-bake/reward.svg)](https://make.fun/bounty/u-bryanphan-one-image-a-friendly-robot-trying-to-bake-febbcbef?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-one-image-a-friendly-robot-trying-to-bake-febbcbef)

# One Image: A Friendly Robot Trying to Bake Bread

- **Bounty slug:** `u-bryanphan-one-image-a-friendly-robot-trying-to-bake-febbcbef`
- **Deliverable:** `robot-bake.png` (1024×1024 PNG)

![A tiny flour-dusted kitchen robot proudly balancing a hilariously lopsided sourdough loaf](robot-bake.png)

## Visual Concept

One instant comic beat: a tiny, earnest cream-and-coral kitchen robot dusted in flour—wearing a crooked mini chef hat and a flour-handprint coral apron—strains on a wide, wobbly stance to hoist an absurdly oversized, hilariously lopsided golden sourdough loaf on a tilted wooden tray. The loaf bulges and leans like a crusty, steaming tower nearly as large as the baker itself, while the robot beams up at its masterpiece in pure pride.

Painted in a textured gouache / Pixar color-script illustration style with a deliberate warm-vs-cool palette (warm cream, coral, matte teal kitchen tiles, golden-amber bread, and soft navy shadows), keeping the silhouette unmistakable even at small thumbnail size and free of any text or watermarks.

## Honest Authorship Note

- **Artwork:** Generated with Gemini Nano Banana image generation. Multiple candidates (7 total across 4 art-directed briefs) were generated and inspected at full resolution and thumbnail scale; candidates with white vignette margins, asymmetric hand anatomy, or overly symmetrical loaves were rejected before selecting the winning 1024×1024 illustration and converting it losslessly to `robot-bake.png`.
- **Entrypoint (`main.py`):** Authored from scratch using only the Python standard library. It locates `robot-bake.png` relative to `__file__`, validates raw PNG structure (signature, 1024×1024 `IHDR`, chunk CRC-32 checksums, `IDAT`, and `IEND`), and exports a copy to `MAKEFUN_OUTPUT_DIR` (defaulting to `/output`) with graceful handling for read-only environments.

## Verification

Run from any working directory (such as `/`) in isolated standard-library mode:

```bash
cd / && python3 -P -s /path/to/main.py
```

To verify export into a writable directory:

```bash
cd / && MAKEFUN_OUTPUT_DIR=/tmp/robot-bake-out python3 -P -s /path/to/main.py
```

## License

MIT — see [LICENSE](LICENSE).
