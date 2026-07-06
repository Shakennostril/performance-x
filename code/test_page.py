from performance_page import PerformancePage

page = PerformancePage(
    page_number=1,
    start_frame=0,
    end_frame=23
)

print()

print("Performance Page")
print("----------------")

print(f"Page        : {page.page_number}")
print(f"Frames      : {page.start_frame}-{page.end_frame}")
print(f"Dialogue    : '{page.dialogue}'")
print(f"Phonemes    : {len(page.phonemes)}")
print(f"Mouth Events: {len(page.mouth_events)}")
print(f"Body Notes  : {len(page.body_notes)}")
print(f"Head Notes  : {len(page.head_notes)}")
print(f"Eye Notes   : {len(page.eye_notes)}")
print(f"Misc Notes  : {len(page.misc_notes)}")