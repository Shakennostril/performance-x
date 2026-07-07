from page_builder import PageBuilder
from renderer import Renderer
import config

builder = PageBuilder()

page = builder.build(0)

page.dialogue = "Dialogue goes here..."

renderer = Renderer()

renderer.render(page)

renderer.save(
    config.OUTPUT_DIR / "page0001.png"
)

builder.close()

print()
print("Performance X")
print("Page generated.")