import numpy as np
import matplotlib.pyplot as plt
from matplotlib.widgets import Slider
from echoxflow import open_recording
from pathlib import Path

DATA_ROOT = Path(r"C:\Users\Mayur Agrawal\Desktop\echoxflow")
zarr_path = DATA_ROOT / "exams/exam_0461304265fb1e80/recording_ca8cf48d06638a31.zarr"

store = open_recording(zarr_path)
vol = store.load_array("3d_brightness_mode")

# Use first frame if multi-frame
v = vol[0] if vol.ndim == 4 else vol
z_max, y_max, x_max = v.shape
print(f"Volume shape: {v.shape}")

# ── Initial slice positions ──────────────────────────────────────
init_z, init_y, init_x = z_max // 2, y_max // 2, x_max // 2

# ── Create figure ────────────────────────────────────────────────
fig, axes = plt.subplots(1, 3, figsize=(15, 6))
plt.subplots_adjust(bottom=0.25)

im0 = axes[0].imshow(v[init_z, :, :], cmap='gray', aspect='auto')
im1 = axes[1].imshow(v[:, init_y, :], cmap='gray', aspect='auto')
im2 = axes[2].imshow(v[:, :, init_x], cmap='gray', aspect='auto')

axes[0].set_title("Axial (Z)")
axes[1].set_title("Coronal (Y)")
axes[2].set_title("Sagittal (X)")

# ── Sliders ──────────────────────────────────────────────────────
ax_z = plt.axes([0.10, 0.15, 0.25, 0.03])
ax_y = plt.axes([0.40, 0.15, 0.25, 0.03])
ax_x = plt.axes([0.70, 0.15, 0.25, 0.03])

slider_z = Slider(ax_z, 'Z (Axial)',    0, z_max - 1, valinit=init_z, valstep=1)
slider_y = Slider(ax_y, 'Y (Coronal)',  0, y_max - 1, valinit=init_y, valstep=1)
slider_x = Slider(ax_x, 'X (Sagittal)', 0, x_max - 1, valinit=init_x, valstep=1)

# ── Update on slider change ──────────────────────────────────────
def update(val):
    z = int(slider_z.val)
    y = int(slider_y.val)
    x = int(slider_x.val)
    im0.set_data(v[z, :, :])
    im1.set_data(v[:, y, :])
    im2.set_data(v[:, :, x])
    fig.canvas.draw_idle()

slider_z.on_changed(update)
slider_y.on_changed(update)
slider_x.on_changed(update)

plt.suptitle("3D Ultrasound — Interactive Slices", fontsize=13)
plt.show()