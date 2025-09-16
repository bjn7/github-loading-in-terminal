from PIL import Image
import os
import time

gif = Image.open("mona24.gif")
frames_folder = "frames"
frame_files = sorted(os.listdir(frames_folder))

duration = gif.info.get('duration', 100)
fps = (1000 / duration)

print(f"Duration per frame: {duration} ms")
print(f"Approximate FPS: {fps:.2f}")
time.sleep(0.5)

frame_number = 0
try:
    while True:
        frame = gif.copy()
        frame.save(os.path.join(frames_folder,
                   f"frame_{frame_number:03d}.png"))
        frame_number += 1
        gif.seek(gif.tell() + 1)
except EOFError:
    pass

bigblock = "█"

shade = "░"


BLOCKS = [shade, bigblock]


def image_to_blocks(image: Image.Image):
    # image = image.resize((22,22), Image.Resampling.BILINEAR)
    image = image.convert("RGBA")
    block_str = ""
    for y in range(image.height):
        for x in range(image.width):
            r, g, b, a = image.getpixel((x, y))
            if a == 0:
                block_str += " "
            else:
                # 72,79,88,255 -> dark shade
                # if r == 72:
                #     block_str += shade
                # else:
                #     block_str += bigblock
                gray = int(0.2126*r + 0.7152*g + 0.0722*b)
                block = BLOCKS[gray * len(BLOCKS) // 256]
                block_str += block
        block_str += "\n"
    return block_str


parsed_images = []
for file in frame_files:
    if not file.lower().endswith(".png"):
        continue

    path = os.path.join(frames_folder, file)
    img = Image.open(path)

    block_art = image_to_blocks(img)
    parsed_images.append(block_art)


# for block_image in parsed_images:
#     os.system("cls" if os.name == "nt" else "clear")
#     print(block_art)
#     time.sleep(fps)

frame_delay = 1 / fps  # convert FPS to seconds per frame

try:
    while True:
        for block_image in parsed_images:
            os.system("cls")  # clear terminal
            print(block_image)
            time.sleep(frame_delay)
except KeyboardInterrupt:
    print("\nAnimation stopped.")
