"""Export the 3D point cloud for the interactive web versions."""
import base64, json
import numpy as np
import lauren_lily_bouquet as L

scene = L.Scene(1080, 1920, 4, 7)
curves = scene.lilies.curves()
turn = np.eye(3, dtype=np.float32)
fixed = scene.pos
petals = scene.lilies.petal_positions(
    np.arange(scene.lilies.petals), curves, turn)
stamens = scene.lilies.stamen_positions(
    np.arange(len(scene.lilies.color) - scene.lilies.petals), curves, turn)
parts = [fixed, petals, stamens]
from butterfly_build import build as build_butterfly
fly_pos, fly_col, fly_colu, fly_flag = build_butterfly(np.random.default_rng(7))
fly_mat=np.full(len(fly_pos),7,np.uint8)
print("anatomical butterfly:",len(fly_pos))
pos = np.concatenate(parts).astype(np.float32)
main_n = len(pos)
color = np.clip(scene.color[:main_n], 0, 255).astype(np.uint8)
material = scene.material[:main_n].astype(np.uint8)
rng = np.random.default_rng(3)
keep = np.sort(rng.choice(main_n, size=min(72000, main_n), replace=False))
pos, color, material = pos[keep], color[keep], material[keep]
print("exported main points:", len(pos))
# interior filler so the dome never looks hollow from above:
# dark leaf/petal points filling the bouquet core
n_fill = 26000
dirs = rng.normal(0, 1, (n_fill, 3)); dirs /= np.linalg.norm(dirs, axis=1, keepdims=True)
dirs[:, 1] = np.abs(dirs[:, 1]) * 0.9 + 0.1
rad = rng.uniform(0.45, 1.58, n_fill)[:, None]
fill_pos = (np.array([0.0, -0.45, 0.0]) + dirs * rad).astype(np.float32)
pink = rng.random(n_fill) < 0.35
fill_col = np.where(pink[:, None],
                    np.array([175, 62, 112], np.uint8),
                    np.array([36, 88, 50], np.uint8)).astype(np.uint8)
fill_mat = np.full(n_fill, 4, np.uint8)  # leaf material tokens
pos = np.concatenate([pos, fill_pos])
color = np.concatenate([color, fill_col])
material = np.concatenate([material, fill_mat])
qpos = np.round(pos * 100).astype(np.int16)
data = {
    "count": int(len(pos)),
    "pos": base64.b64encode(qpos.tobytes()).decode(),
    "col": base64.b64encode(color.tobytes()).decode(),
    "mat": base64.b64encode(material.tobytes()).decode(),
    "tokens": [list(t) for t in L.TOKENS],
    "fly": {
        "count": int(len(fly_pos)),
        "pos": base64.b64encode(np.round(fly_pos * 100).astype(np.int16).tobytes()).decode(),
        "col": base64.b64encode(fly_col.tobytes()).decode(),
        "mat": base64.b64encode(fly_mat.tobytes()).decode(),
        "colu": base64.b64encode(fly_colu.tobytes()).decode(),
        "flag": base64.b64encode(fly_flag.tobytes()).decode(),
    },
}
import gzip
blob = gzip.compress(json.dumps(data).encode(), 9)
open("points.gz.b64", "w").write(base64.b64encode(blob).decode())
open("points.json", "w").write(json.dumps(data))
print("exported", len(pos), "points")
