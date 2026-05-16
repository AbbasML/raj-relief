from PIL import Image

img_path = r"C:\Users\lokha\.gemini\antigravity\brain\59753c28-61be-4ecd-a40e-f5564463b129\raj_relief_logo_interlocking_1778935702098.png"
out_path = r"C:\Users\lokha\.gemini\antigravity\brain\59753c28-61be-4ecd-a40e-f5564463b129\raj_relief_logo_interlocking_transparent.png"
site_img_path = r"C:\Users\lokha\OneDrive\Desktop\Raj trading mini project\RajRelieflogo.png"

try:
    img = Image.open(img_path).convert("RGBA")
    datas = img.getdata()

    newData = []
    for r, g, b, a in datas:
        lum = max(r, g, b)
        if lum < 15:
            newData.append((r, g, b, 0))
        elif lum < 120:
            alpha = int(((lum - 15) / 105.0) * 255)
            newData.append((r, g, b, alpha))
        else:
            newData.append((r, g, b, 255))

    img.putdata(newData)
    img.save(out_path, "PNG")
    img.save(site_img_path, "PNG")
    print("Saved transparent images.")
except Exception as e:
    print("Error:", e)
