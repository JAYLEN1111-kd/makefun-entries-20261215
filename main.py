import os

ENTRY = """ONE FORMULA, SAME FACE
Lock block (never edit): "Mara Voss, 34, sharp cheekbones, green eyes, small scar through left eyebrow, black bob with silver streak, freckles across nose"
Template: [LOCK], [wardrobe], [scene/action], [camera: 85mm portrait, eye-level], style: warm cinematic realism, soft grain; light: golden side-light from frame left, teal-and-amber palette; seed [####], character reference ON, face weight high.
Same Mara, three scenes:
1. Mara Voss... in a raincoat, neon alley at dusk, looking over shoulder.
2. Mara Voss... in a linen suit, sunlit library, reaching for a top shelf.
3. Mara Voss... in a flight jacket, desert runway at dawn, holding a helmet.
Checklist: scar on the correct brow? bob + silver streak intact? light still from frame left? palette still teal/amber, no neon creep? eyes green, age unchanged? Two fails = regenerate, don't patch."""

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w") as f:
    f.write(ENTRY)
print(ENTRY)
