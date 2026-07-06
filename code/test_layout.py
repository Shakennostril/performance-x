from layout import Layout

layout = Layout()

print("Testing Layout")
print("-" * 40)

for i in range(12):
    rect = layout.thumbnail_rect(i)

    print(
        f"Thumbnail {i:02d}: "
        f"x={rect.x}, "
        f"y={rect.y}, "
        f"width={rect.width}, "
        f"height={rect.height}"
    )