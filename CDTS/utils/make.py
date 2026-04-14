from PIL import Image, ImageDraw, ImageFont

def make_base_image(
    filepath="base.png",
    width=800,
    height=400,
    font_size=35,
    rect_width=100,
    rect_height=300,
    text1="A",
    text2="B",
):
    image = Image.new("RGB", (width, height), color="white")
    draw = ImageDraw.Draw(image)

    left_rect = (
        50,
        (height - rect_height) // 2,
        50 + rect_width,
        (height + rect_height) // 2,
    )
    right_rect = (
        width - 50 - rect_width,
        (height - rect_height) // 2,
        width - 50,
        (height + rect_height) // 2,
    )
    circle_radius = width // 8
    left_circle_center = (3 * width // 8 - 10, height // 2)
    right_circle_center = (5 * width // 8 + 10, height // 2)

    # 绘制左侧长方形
    draw.rectangle(left_rect, outline="black")
    # 绘制右侧长方形
    draw.rectangle(right_rect, outline="black")
    # 绘制左侧圆形
    draw.ellipse(
        [
            left_circle_center[0] - circle_radius,
            left_circle_center[1] - circle_radius,
            left_circle_center[0] + circle_radius,
            left_circle_center[1] + circle_radius,
        ],
        outline="black",
    )
    # 绘制右侧圆形
    draw.ellipse(
        [
            right_circle_center[0] - circle_radius,
            right_circle_center[1] - circle_radius,
            right_circle_center[0] + circle_radius,
            right_circle_center[1] + circle_radius,
        ],
        outline="black",
    )

    # 添加文本标签
    font = ImageFont.load_default(font_size)
    draw.text(
        (
            left_circle_center[0] - font_size // 4,
            left_circle_center[1] - font_size // 2,
        ),
        text1,
        fill="black",
        font=font,
    )
    draw.text(
        (
            right_circle_center[0] - font_size // 4,
            right_circle_center[1] - font_size // 2,
        ),
        text2,
        fill="black",
        font=font,
    )

    # 保存图像到指定路径
    image.save(filepath)


def make_image(
    image_list_left,
    image_list_right,
    filepath="exp.png",
    width=800,
    height=400,
    font_size=35,
    rect_width=100,
    rect_height=300,
    text1="A",
    text2="B",
):
    image = Image.new("RGB", (width, height), color="white")
    draw = ImageDraw.Draw(image)

    left_rect = (
        50,
        (height - rect_height) // 2,
        50 + rect_width,
        (height + rect_height) // 2,
    )
    right_rect = (
        width - 50 - rect_width,
        (height - rect_height) // 2,
        width - 50,
        (height + rect_height) // 2,
    )
    circle_radius = width // 8
    left_circle_center = (3 * width // 8 - 10, height // 2)
    right_circle_center = (5 * width // 8 + 10, height // 2)

    # 绘制左侧长方形
    draw.rectangle(left_rect, outline="black")
    # 绘制右侧长方形
    draw.rectangle(right_rect, outline="black")
    # 绘制左侧圆形
    draw.ellipse(
        [
            left_circle_center[0] - circle_radius,
            left_circle_center[1] - circle_radius,
            left_circle_center[0] + circle_radius,
            left_circle_center[1] + circle_radius,
        ],
        outline="black",
    )
    # 绘制右侧圆形
    draw.ellipse(
        [
            right_circle_center[0] - circle_radius,
            right_circle_center[1] - circle_radius,
            right_circle_center[0] + circle_radius,
            right_circle_center[1] + circle_radius,
        ],
        outline="black",
    )

    # 添加文本标签
    font = ImageFont.load_default(font_size)
    draw.text(
        (
            left_circle_center[0] - font_size // 4,
            left_circle_center[1] - font_size // 2,
        ),
        text1,
        fill="black",
        font=font,
    )
    draw.text(
        (
            right_circle_center[0] - font_size // 4,
            right_circle_center[1] - font_size // 2,
        ),
        text2,
        fill="black",
        font=font,
    )

    for idx, img_path in enumerate(image_list_left):
        with Image.open(img_path) as img:
            img = img.resize(
                (rect_width-10, rect_height // 6), Image.LANCZOS
            )
            pos_x = left_rect[0]+5
            pos_y = left_rect[1] + idx * rect_height // len(
                image_list_left
            )  # Stack images vertically
            image.paste(img, (pos_x, pos_y))
            
    if image_list_right:
        for idx, img_path in enumerate(image_list_right):
            with Image.open(img_path) as img:
                img = img.resize(
                    (rect_width-10, rect_height // 6), Image.LANCZOS
                )
                pos_x = right_rect[0]+5
                pos_y = right_rect[1] + idx * rect_height // len(
                    image_list_right
                )  # Stack images vertically
                image.paste(img, (pos_x, pos_y))

    image.save(filepath)


def make_image_list(image_selected, A_num, B_num):
    if A_num == "Min":
        image_list_left = [image_selected[0]]
    else:
        image_list_left = image_selected[: int(A_num)]
    if B_num == "Max":
        image_list_right = None
    else:
        image_list_right = image_selected[int(B_num):2*int(B_num)]
    return image_list_left, image_list_right


if __name__ == "__main__":
    make_base_image()
