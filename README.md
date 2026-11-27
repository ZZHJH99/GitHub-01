# 图像读取与灰度转换 Demo

## 这是什么
用 Python + OpenCV 实现的第一个图像处理脚本：读取图片、转灰度、保存、显示。

## 实现步骤
1. 用 NumPy 生成一张测试图（白底三个黑圆）
2. `cv2.imread` 读取图片
3. `cv2.cvtColor` 转为灰度图
4. `cv2.imwrite` 保存结果
5. `cv2.imshow` 显示原图和灰度图

## 运行方式
```
pip install opencv-python numpy
python first.py
```

## 效果
原图彩色 → 灰度图黑白，见 test.jpg / gray.jpg

## 学到什么
- 图像在程序里是一个像素矩阵，shape 为（高, 宽, 通道数）
- 灰度化是把三个颜色通道压成一个亮度通道
- OpenCV 的颜色顺序是 BGR，不是 RGB
