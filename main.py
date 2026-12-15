import os

ENTRY = """SAME-FACE FORMULA:paste verbatim;edit only[slots],never reword/reorder locks.
FACE:Mira,34,oval face,close-set almond dark-brown eyes,straight thick brows,narrow nose/rounded tip,full lower lip,mole left cheek,warm-olive skin/visible pores,black centre-part hair to collarbone,no fringe.
STYLE+LIGHT:muted teal/ochre editorial photo,35mm grain;warm 3200K key 45deg left,faint cool rim right,low contrast.
TEMPLATE:"[FACE].[POSE=standing,eyes to lens][WARDROBE=cream knit][CAMERA=50mm waist-up][SCENE=studio].[STYLE+LIGHT]."Same model,seed481516,CFG6,img2img denoise.35.Negative:other/twin person,age shift,beauty filter,plastic skin,extra fingers,moved mole/hairline,neon,harsh flash.
SCENES(locks identical):1 cream knit/studio.2 rust coat/rainy market/umbrella.3 navy blazer/library/reading,face to lens.
REUSE:swap name+FACE once per character;keep slot order/style/light/seed.
CHECK:mole left?eyes/brows/nose/lips/hairline same?key-left,teal/ochre,grain?5 fingers?Any no=reject,rerun seed/CFG."""

def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)

if __name__ == "__main__":
    main()
