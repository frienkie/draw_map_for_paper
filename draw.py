import ezdxf

# ===== 参数 =====
length = 3.9
width = 0.9
nx = 3
ny = 3
dx = 5.9
dy = 2.9

offset_line = 4.0   # 虚线距离最右边矩形 4m

# ===== 创建DXF =====
doc = ezdxf.new(dxfversion="R2010")
msp = doc.modelspace()

# ===== 创建虚线图层 =====
doc.layers.new(name="DASHED", dxfattribs={
    "linetype": "DASHED"
})

# ===== 画矩形函数 =====
def draw_rectangle(cx, cy, length, width):
    x0 = cx - length / 2
    y0 = cy - width / 2
    x1 = cx + length / 2
    y1 = cy + width / 2

    msp.add_lwpolyline([
        (x0, y0),
        (x1, y0),
        (x1, y1),
        (x0, y1),
        (x0, y0)
    ])

# ===== 生成阵列 =====
for j in range(ny):
    for i in range(nx):
        cx = i * dx
        cy = j * dy
        draw_rectangle(cx, cy, length, width)

# ===== 计算最右边界 =====
rightmost_center = (nx - 1) * dx
rightmost_edge = rightmost_center + length / 2

# ===== 计算整体高度 =====
bottom_edge = -width / 2
top_edge = (ny - 1) * dy + width / 2

# ===== 虚线x坐标 =====
line_x = rightmost_edge + offset_line

# ===== 画垂直虚线 =====
msp.add_line(
    (line_x, bottom_edge),
    (line_x, top_edge),
    dxfattribs={"layer": "DASHED"}
)

# ===== 保存 =====
doc.saveas("rect_array_with_line.dxf")

print("完成：rect_array_with_line.dxf 已生成")