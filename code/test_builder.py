from page_builder import PageBuilder

builder = PageBuilder()

page = builder.build(0)

print()
print("===================================")
print("Performance Page")
print("===================================")
print()

for event in page.mouth_events:

    print(
        f"Frame {event.frame:04d}   "
        f"Score {event.score:6.2f}   "
        f"Hold {event.hold_length:2d}"
    )

builder.close()