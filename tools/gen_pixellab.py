#!/usr/bin/env python3
"""PixelLab 픽셀아트 생성 파이프라인 (몬스터버스 타이탄 + 군대 적).
사용법:
  python3 tools/gen_pixellab.py sample          # 고질라 측면 샘플 1장 (검수용)
  python3 tools/gen_pixellab.py titans          # 타이탄 로스터 전체
  python3 tools/gen_pixellab.py military        # 군대 적 전체
  python3 tools/gen_pixellab.py all             # 전부
크레딧 사용량은 호출마다 출력됨.
"""
import os, sys, json, base64, urllib.request, pathlib, time

TOKEN = os.environ.get("PIXELLAB_API_TOKEN", "11a760d4-e64e-4ada-9e7a-8d65557ba027")
API = "https://api.pixellab.ai/v1/generate-image-pixflux"
OUT = pathlib.Path(__file__).resolve().parent.parent / "assets" / "raw"
OUT.mkdir(parents=True, exist_ok=True)

# 32비트 풍 공통 스타일(팔레트/룩 일관성 위해 모든 프롬프트에 부착)
STYLE = ("detailed 32-bit era pixel art, rich shading, clean single-color dark outline, "
         "side view profile facing right, full body visible, side-scroller game sprite, "
         "vibrant but moody palette, no text")

# 사이드스크롤러라 전부 측면(오른쪽). 게임에서 왼쪽은 미러.
TITANS = [
    ("godzilla",      "Godzilla 2021 Monsterverse, massive atomic kaiju dinosaur, dark charcoal-grey scaly skin, jagged glowing blue-white dorsal back spikes, muscular thick tail, roaring"),
    ("kong",          "King Kong Monsterverse, giant brown-grey gorilla, muscular, battle scars, fierce, standing on two legs"),
    ("ghidorah",      "King Ghidorah, golden three-headed dragon kaiju, two large bat wings, two long necks with horned heads, electric crackle, menacing"),
    ("mothra",        "Mothra, giant divine moth kaiju, blue and orange patterned wings, glowing antennae, elegant"),
    ("rodan",         "Rodan, giant fiery pteranodon kaiju, molten orange-red rocky skin, large wings spread, volcanic embers"),
    ("mechagodzilla", "Mechagodzilla, robotic metal kaiju, gunmetal armor plating, red glowing eyes and chest core, mechanical tail, menacing robot dinosaur"),
    ("skullcrawler",  "Skull Crawler from Kong Skull Island, pale grey reptilian two-armed monster, long whip tail, skull-like head, gaping fanged mouth"),
    ("shimo",         "Shimo titan, huge ancient four-legged ice kaiju, frost-covered spiky back, icy blue breath, mammoth-like"),
]

MILITARY = [
    ("attack_helicopter", "military attack helicopter, side view, green camo, spinning rotor blades, missile pods, flying"),
    ("fighter_jet",       "military fighter jet F-18, side view, grey fuselage, afterburner flame, flying fast"),
    ("battle_tank",       "military battle tank, side view, green camo, long cannon barrel, treads, army vehicle"),
    ("soldier",           "tiny army soldier, side view, green helmet and uniform, holding rifle, running"),
    ("missile_truck",     "military missile launcher truck, side view, green camo, raised missile rack"),
]

def gen(name, desc, size=128, no_bg=True):
    body = {
        "description": f"{desc}, {STYLE}",
        "negative_description": "front view, blurry, low detail, watermark, signature, multiple characters",
        "image_size": {"width": size, "height": size},
        "no_background": no_bg,
        "text_guidance_scale": 8.0,
        "outline": "single color black outline",
        "shading": "detailed shading",
        "detail": "highly detailed",
    }
    req = urllib.request.Request(API, data=json.dumps(body).encode(),
        headers={"Authorization": f"Bearer {TOKEN}", "Content-Type": "application/json"})
    with urllib.request.urlopen(req, timeout=180) as r:
        data = json.load(r)
    png = base64.b64decode(data["image"]["base64"])
    path = OUT / f"{name}.png"
    path.write_bytes(png)
    usage = data.get("usage", {})
    print(f"  ✓ {name:18s} -> {path.relative_to(OUT.parent.parent)}  ({len(png)} bytes, usage={usage})")
    return path

def run(items, size=128):
    print(f"생성 시작: {len(items)}개 (size={size})")
    for name, desc in items:
        try:
            gen(name, desc, size=size)
            time.sleep(0.5)
        except Exception as e:
            print(f"  ✗ {name}: {e}")

if __name__ == "__main__":
    cmd = sys.argv[1] if len(sys.argv) > 1 else "sample"
    if cmd == "sample":
        gen(*TITANS[0], size=128)
    elif cmd == "titans":
        run(TITANS, 128)
    elif cmd == "military":
        run(MILITARY, 96)
    elif cmd == "all":
        run(TITANS, 128); run(MILITARY, 96)
    else:
        print("usage: gen_pixellab.py [sample|titans|military|all]")
