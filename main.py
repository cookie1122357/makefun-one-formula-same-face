import os

TEXT = """Character lock: Maya, 25, light freckles, messy auburn dreadlocks, round tortoiseshell glasses, oversized black hoodie. Keep her face, age, hair, glasses, and outfit identical in every image.

Prompt template: Create three separate cinematic images of the same Maya. Scene 1: [SCENE 1]. Scene 2: [SCENE 2]. Scene 3: [SCENE 3]. Use soft cinematic key light, warm amber rim light, and subtle 35mm film grain in all three scenes. Preserve Maya's exact features and style; vary only the scene, pose, and expression.

Scene slots: [SCENE 1: Maya at dual monitors at 3 a.m.] [SCENE 2: Maya stirring instant ramen.] [SCENE 3: Maya high-fiving an orange cat beside a flowchart-covered whiteboard.]

Quality checklist: same face; freckles visible; glasses shape consistent; amber rim light present; film grain consistent; hands natural and correctly formed."""
LIMIT = 1000


def main():
    text = TEXT.strip()
    slots = text.count("[SCENE")
    assert 1 <= len(text) <= LIMIT and slots >= 3
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text)


if __name__ == "__main__":
    main()
