"""Parametric SO-101 gripper pad starter script (CAD as Code with build123d).

Based on Section 4 of @Sprytixl's guide:
"Robotics Engineering with Gemini 4: From a Photo to a Real Robot (Full Guide)".

Tip: Change a single dimension constant below and rerun to regenerate the STL.
Always print a small ~2 cm fit-test piece before printing a full mechanical part.
"""

from pathlib import Path
from build123d import Box, BuildPart, Cylinder, Locations, Mode, export_stl

# =========================
# 参数区（单位：毫米 mm）
# 修改任意数值后重新运行即可导出新的 STL
# =========================
PAD_LENGTH_MM = 40.0         # 夹爪垫片长度（改为 50.0 即可 1 秒得到加长版）
PAD_WIDTH_MM = 18.0          # 夹爪垫片宽度
PAD_THICKNESS_MM = 4.0       # 夹爪垫片厚度（建议 >= 2.5 mm 保证 3D 打印强度）
HOLE_OFFSET_X_MM = 15.0      # M3 安装孔相对垫片中心的 X 偏移量
M3_CLEARANCE_RADIUS_MM = 1.6 # M3 螺丝通孔半径（直径 3.2 mm，含 0.2 mm 间隙）
OUTPUT_STL = Path(__file__).with_name("gripper_pad.stl")


def build_gripper_pad(
    length_mm: float = PAD_LENGTH_MM,
    width_mm: float = PAD_WIDTH_MM,
    thickness_mm: float = PAD_THICKNESS_MM,
    hole_offset_x_mm: float = HOLE_OFFSET_X_MM,
    hole_radius_mm: float = M3_CLEARANCE_RADIUS_MM,
):
    """Build a rectangular gripper pad with one M3 through-hole."""
    with BuildPart() as pad:
        Box(length_mm, width_mm, thickness_mm)
        with Locations((hole_offset_x_mm, 0.0, 0.0)):
            Cylinder(radius=hole_radius_mm, height=thickness_mm, mode=Mode.SUBTRACT)
    return pad.part


if __name__ == "__main__":
    part = build_gripper_pad()
    export_stl(part, str(OUTPUT_STL))
    print(
        f"Exported {OUTPUT_STL.name} "
        f"({PAD_LENGTH_MM} x {PAD_WIDTH_MM} x {PAD_THICKNESS_MM} mm, "
        f"M3 hole r={M3_CLEARANCE_RADIUS_MM} mm at x={HOLE_OFFSET_X_MM} mm)"
    )
