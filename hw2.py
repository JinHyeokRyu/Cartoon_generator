import cv2

img_path = 'tree.jpg'

# load image
img = cv2.imread(img_path)

if img is None:
    raise ValueError("이미지를 불러올 수 없습니다.")

img = cv2.resize(img, (440, 800), interpolation=cv2.INTER_AREA)

# 1. color simplifying (bilateral filtering)
color = img.copy()
for _ in range(7):
    color = cv2.bilateralFilter(color, d=9, sigmaColor=75, sigmaSpace=75)

# 2. convert to grayscale
gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)

# 3. remove noise
gray_blur = cv2.medianBlur(gray, 1)

# 4. edge detection (Adaptive Threshold)
edges = cv2.adaptiveThreshold(
    gray_blur,
    255,
    cv2.ADAPTIVE_THRESH_MEAN_C,
    cv2.THRESH_BINARY,
    blockSize=9,
    C=15
)

# 5. compose
edges_colored = cv2.cvtColor(edges, cv2.COLOR_GRAY2BGR)
cartoon = cv2.bitwise_and(color, edges_colored)

# 6. display
cv2.imshow("Cartoon", cartoon)
cv2.waitKey(0)
cv2.destroyAllWindows()