from pathlib import Path
from echoxflow import open_recording

DATA_ROOT = Path(r"C:\Users\Mayur Agrawal\Desktop\echoxflow")
zarr_path = DATA_ROOT / "exams/exam_0461304265fb1e80/recording_ca8cf48d06638a31.zarr"

store = open_recording(zarr_path)

# ── See all arrays in this recording ────────────────────────────
print("All arrays:")
for p in store.array_paths:
    print(" ", p)

import numpy as np
import matplotlib.pyplot as plt

# ── Load 3D volume ───────────────────────────────────────────────
vol = store.load_array("3d_brightness_mode")
print("Volume shape:", vol.shape)  # e.g. (frames, Z, Y, X) or (Z, Y, X)

# ── Show 3 orthogonal slice views (like MRI) ─────────────────────
v = vol[0] if vol.ndim == 4 else vol   # first frame if multi-frame

fig, axes = plt.subplots(1, 3, figsize=(15, 5))
fig.suptitle("3D Ultrasound — Orthogonal Slices", fontsize=14)

mid = [s // 2 for s in v.shape]

axes[0].imshow(v[mid[0], :, :], cmap='gray', aspect='auto')
axes[0].set_title(f"Axial (Z={mid[0]})")

axes[1].imshow(v[:, mid[1], :], cmap='gray', aspect='auto')
axes[1].set_title(f"Coronal (Y={mid[1]})")

axes[2].imshow(v[:, :, mid[2]], cmap='gray', aspect='auto')
axes[2].set_title(f"Sagittal (X={mid[2]})")

plt.tight_layout()
plt.savefig("3d_scan_slices.png", dpi=150)
plt.show()