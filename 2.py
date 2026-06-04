from pathlib import Path
from echoxflow import find_recordings, load_croissant, render_recording_video

DATA_ROOT = Path(r"C:\Users\Mayur Agrawal\Desktop\echoxflow")

catalog = load_croissant(DATA_ROOT / "croissant.json")

records = find_recordings(
    croissant=catalog,
    array_paths=("2d_brightness_mode", "2d_color_doppler_velocity", "2d_color_doppler_power"),
    require_all=True,
)

print(f"Found {len(records)} total recordings")

# ── Only use recordings that exist locally ───────────────────────
local_records = [
    r for r in records
    if (DATA_ROOT / r.zarr_path).exists()
]

print(f"Found {len(local_records)} LOCAL recordings")

if not local_records:
    print("No local recordings found! Check your exam folder name.")
else:
    record = local_records[0]
    print(f"Using: {record.exam_id} / {record.recording_id}")

    output = DATA_ROOT / "output.mp4"
    render_recording_video(record, output, view_mode="both", root=DATA_ROOT)
    print("Done! Video saved to:", output)