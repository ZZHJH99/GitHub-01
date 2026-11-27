import cv2
import numpy as np

# 1. 生成测试图（白底，三个黑圆）
img = np.ones((400, 600, 3), dtype=np.uint8) * 255
cv2.circle(img, (150, 200), 60, (0, 0, 0), -1)
cv2.circle(img, (350, 200), 45, (0, 0, 0), -1)
cv2.circle(img, (250, 320), 70, (0, 0, 0), -1)
cv2.imwrite("test.jpg", img)
print("测试图已生成")

# 2. 读图
img = cv2.imread("test.jpg")
print("图片尺寸:", img.shape)

# 3. 转灰度
gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)

# 4. 保存
cv2.imwrite("gray.jpg", gray)
print("灰度图已保存")

# 5. 显示
cv2.imshow("original", img)
cv2.imshow("gray", gray)
cv2.waitKey(0)
cv2.destroyAllWindows()
