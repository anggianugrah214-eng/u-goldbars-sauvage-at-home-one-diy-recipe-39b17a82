import os

ENTRY = """Sauvage-inspired DIY (original, not the commercial formula) — 10 g concentrate
Top: Calabrian bergamot FCF oil 2.4 g. Heart: lavender oil 1.6 g, Sichuan pepper oil 0.5 g, star anise oil 0.25 g. Base: ambroxan 10% in DPG 4.6 g, vanilla 10% in ethanol 0.65 g. Ambroxan gives the dry woody-amber trail, bergamot the bright opening, pepper/anise spicy lift over lavender.
Weigh on a 0.01 g scale into glass: ambroxan + vanilla first, then lavender, pepper, anise; bergamot last. Cap and macerate 14 days dark/cool, swirling daily.
Dilute 1.5 g concentrate + 8.5 g perfumer's alcohol (96% ethanol) = 10 g, 15% EDT. Rest 2 days, test on paper; adjust only in 0.05 g steps and log changes.
Safety: patch-test diluted spray inside elbow, wait 24 h, stop if irritated. FCF bergamot lowers phototoxicity risk. Ethanol is flammable: no flames/sparks, ventilate, wear gloves/eye protection, never ingest, keep from eyes/children. Store sealed, labelled, dark and cool; use within 6 months."""

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(ENTRY)
