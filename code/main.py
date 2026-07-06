from page_builder import PageBuilder
from renderer import Renderer

builder = PageBuilder()

page = builder.build(0)

renderer = Renderer()

renderer.draw_grid()

renderer.draw_dialogue(
    "Dialogue goes here..."
)

renderer.draw_mouths(page)

renderer.save("../output/page0001.png")

builder.close()

print("Done.")