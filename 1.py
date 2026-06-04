# import zarr
# import numpy as np
# import matplotlib.pyplot as plt
# import matplotlib.gridspec as gridspec
# import os

# # ── Use absolute path ────────────────────────────────────────────
# zarr_path = r"C:\Users\Mayur Agrawal\Desktop\echoxflow\recording_0af2f0036c94ab88.zarr"

# # Verify path exists before opening
# print("Path exists:", os.path.exists(zarr_path))
# print("Contents:", os.listdir(zarr_path))

# # Open the zarr store
# z = zarr.open(zarr_path, mode='r')

# # ── Debug: inspect actual structure ─────────────────────────────
# print("\nZarr tree:")
# print(z.tree())
# print("\nRoot keys:", list(z.keys()))

# # ── Auto-detect the data group ──────────────────────────────────
# if 'data' in z:
#     data_group = z['data']
# elif len(list(z.keys())) > 0:
#     data_group = z
# else:
#     raise ValueError("Cannot find data in zarr store. Check path.")

# print("\nAvailable arrays:")
# for name in data_group.keys():
#     arr = data_group[name]
#     print(f"  {name}: shape={arr.shape}, dtype={arr.dtype}")

# # ── Load arrays safely ──────────────────────────────────────────
# def load(name):
#     if name in data_group:
#         return data_group[name][:]
#     else:
#         print(f"  WARNING: '{name}' not found, skipping.")
#         return None

# bmode      = load('2d_brightness_mode')
# doppler_v  = load('2d_color_doppler_velocity')
# doppler_p  = load('2d_color_doppler_power')
# ecg        = load('ecg')
# timestamps = load('timestamps')

# # ── Pick middle frame ────────────────────────────────────────────
# frame_idx = len(bmode) // 2
# print(f"\nUsing frame {frame_idx} of {len(bmode)}")
# print(f"B-mode shape: {bmode.shape}, dtype: {bmode.dtype}")

# # ── Figure layout ────────────────────────────────────────────────
# fig = plt.figure(figsize=(16, 10))
# fig.suptitle("EchoXFlow — Echocardiography Recording", fontsize=16, fontweight='bold')
# gs = gridspec.GridSpec(2, 3, figure=fig, hspace=0.4, wspace=0.35)

# # 1. B-Mode ultrasound
# ax1 = fig.add_subplot(gs[0, 0])
# ax1.imshow(bmode[frame_idx], cmap='gray', aspect='auto', origin='upper')
# ax1.set_title(f"B-Mode Ultrasound\n(Frame {frame_idx}/{len(bmode)})")
# ax1.set_xlabel("Width (pixels)")
# ax1.set_ylabel("Depth (pixels)")

# # 2. Color Doppler Velocity
# ax2 = fig.add_subplot(gs[0, 1])
# if doppler_v is not None:
#     im2 = ax2.imshow(doppler_v[frame_idx], cmap='RdBu_r', aspect='auto', origin='upper')
#     plt.colorbar(im2, ax=ax2, label='Velocity')
# ax2.set_title("Color Doppler Velocity")
# ax2.set_xlabel("Width (pixels)")
# ax2.set_ylabel("Depth (pixels)")

# # 3. Color Doppler Power
# ax3 = fig.add_subplot(gs[0, 2])
# if doppler_p is not None:
#     im3 = ax3.imshow(doppler_p[frame_idx], cmap='hot', aspect='auto', origin='upper')
#     plt.colorbar(im3, ax=ax3, label='Power')
# ax3.set_title("Color Doppler Power")
# ax3.set_xlabel("Width (pixels)")
# ax3.set_ylabel("Depth (pixels)")

# # 4. B-Mode + Doppler overlay
# ax4 = fig.add_subplot(gs[1, 0])
# ax4.imshow(bmode[frame_idx], cmap='gray', aspect='auto', origin='upper')
# if doppler_v is not None:
#     doppler_masked = np.ma.masked_where(doppler_v[frame_idx] == 0, doppler_v[frame_idx])
#     ax4.imshow(doppler_masked, cmap='RdBu_r', alpha=0.5, aspect='auto', origin='upper')
# ax4.set_title("B-Mode + Doppler Overlay")
# ax4.set_xlabel("Width (pixels)")
# ax4.set_ylabel("Depth (pixels)")

# # 5. ECG signal
# ax5 = fig.add_subplot(gs[1, 1:])
# if ecg is not None:
#     ax5.plot(ecg, color='lime', linewidth=0.8, label='ECG')
#     ax5.set_facecolor('black')
#     ax5.grid(True, alpha=0.3)
#     ax5.legend()
# ax5.set_title("ECG Signal")
# ax5.set_xlabel("Sample")
# ax5.set_ylabel("Amplitude")

# plt.savefig("echocardiography_overview.png", dpi=150, bbox_inches='tight')
# plt.show()
# print("Saved: echocardiography_overview.png")




import zarr
import numpy as np
import matplotlib.pyplot as plt
import matplotlib.gridspec as gridspec

zarr_path = r"C:\Users\Mayur Agrawal\Desktop\echoxflow\recording_0af2f0036c94ab88.zarr"

# ── Open data subgroup directly ──────────────────────────────────
data_group = zarr.open_group(zarr_path + "/data", mode='r')

print("Data keys:", list(data_group.keys()))

# ── Load arrays safely ──────────────────────────────────────────
def load(name):
    if name in data_group:
        print(f"  Loading {name}: {data_group[name].shape}")
        return data_group[name][:]
    else:
        print(f"  WARNING: '{name}' not found")
        return None

bmode      = load('2d_brightness_mode')
doppler_v  = load('2d_color_doppler_velocity')
doppler_p  = load('2d_color_doppler_power')
ecg        = load('ecg')
timestamps = load('timestamps')

# ── Pick middle frame ────────────────────────────────────────────
frame_idx = len(bmode) // 2
print(f"\nUsing frame {frame_idx} of {len(bmode)}, shape: {bmode.shape}")

# ── Figure layout ────────────────────────────────────────────────
fig = plt.figure(figsize=(16, 10))
fig.suptitle("EchoXFlow — Echocardiography Recording", fontsize=16, fontweight='bold')
gs = gridspec.GridSpec(2, 3, figure=fig, hspace=0.4, wspace=0.35)

# 1. B-Mode ultrasound
ax1 = fig.add_subplot(gs[0, 0])
ax1.imshow(bmode[frame_idx], cmap='gray', aspect='auto', origin='upper')
ax1.set_title(f"B-Mode Ultrasound\n(Frame {frame_idx}/{len(bmode)})")
ax1.set_xlabel("Width (pixels)")
ax1.set_ylabel("Depth (pixels)")

# 2. Color Doppler Velocity
ax2 = fig.add_subplot(gs[0, 1])
if doppler_v is not None:
    im2 = ax2.imshow(doppler_v[frame_idx], cmap='RdBu_r', aspect='auto', origin='upper')
    plt.colorbar(im2, ax=ax2, label='Velocity')
ax2.set_title("Color Doppler Velocity")
ax2.set_xlabel("Width (pixels)")
ax2.set_ylabel("Depth (pixels)")

# 3. Color Doppler Power
ax3 = fig.add_subplot(gs[0, 2])
if doppler_p is not None:
    im3 = ax3.imshow(doppler_p[frame_idx], cmap='hot', aspect='auto', origin='upper')
    plt.colorbar(im3, ax=ax3, label='Power')
ax3.set_title("Color Doppler Power")
ax3.set_xlabel("Width (pixels)")
ax3.set_ylabel("Depth (pixels)")

# 4. B-Mode + Doppler overlay
ax4 = fig.add_subplot(gs[1, 0])
ax4.imshow(bmode[frame_idx], cmap='gray', aspect='auto', origin='upper')
if doppler_v is not None:
    doppler_masked = np.ma.masked_where(doppler_v[frame_idx] == 0, doppler_v[frame_idx])
    ax4.imshow(doppler_masked, cmap='RdBu_r', alpha=0.5, aspect='auto', origin='upper')
ax4.set_title("B-Mode + Doppler Overlay")
ax4.set_xlabel("Width (pixels)")
ax4.set_ylabel("Depth (pixels)")

# 5. ECG signal
ax5 = fig.add_subplot(gs[1, 1:])
if ecg is not None:
    ax5.plot(ecg, color='lime', linewidth=0.8, label='ECG')
    ax5.set_facecolor('black')
    ax5.grid(True, alpha=0.3)
    ax5.legend()
ax5.set_title("ECG Signal")
ax5.set_xlabel("Sample")
ax5.set_ylabel("Amplitude")

plt.savefig("echocardiography_overview.png", dpi=150, bbox_inches='tight')
plt.show()
print("Saved: echocardiography_overview.png")