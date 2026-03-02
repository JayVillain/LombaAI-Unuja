from paddleocr import PaddleOCR

# Model load sekali saat server start
ocr = PaddleOCR(lang='en', use_angle_cls=False)

def read_text(image_path):
    result = ocr.ocr(image_path)

    texts = []
    for line in result[0]:
        texts.append(line[1][0])

    return texts