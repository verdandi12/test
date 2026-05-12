# YOLOv12 超速检测管理系统（第一阶段）

本阶段目标：
- 能打开 PyQt5 窗口
- 点击“开始检测”后显示摄像头画面
- 点击“停止检测”后关闭画面并释放摄像头

---

## 1. 先确认你的项目目录

你的目录应该类似：

```text
D:\yolov3\yolo_speed_project
├─ main.py
├─ gui.py
├─ logs\
├─ output\
└─ videos\
```

如果 `logs/output/videos` 不存在，可以手动创建。

---

## 2. 在 PyCharm 里“导入项目”（最推荐）

1. 打开 **PyCharm**。
2. 点击 **Open**（不是 New Project）。
3. 选择目录：`D:\yolov3\yolo_speed_project`。
4. 等 PyCharm 索引完成。
5. 打开 `File -> Settings -> Project: ... -> Python Interpreter`。
6. 选择你已经配置好的虚拟环境 `venv`（Existing Interpreter）。
7. 点击 `Apply` 和 `OK`。

> 到这一步，项目就“导入”完成了。

---

## 3. 在 VS Code 里“导入项目”（可选）

1. 打开 **VS Code**。
2. 点击 `File -> Open Folder`。
3. 选择：`D:\yolov3\yolo_speed_project`。
4. 按 `Ctrl+Shift+P`，输入 `Python: Select Interpreter`。
5. 选择你的 `venv` 解释器。

---

## 4. 安装依赖（如果你已经装过，可跳过）

在项目根目录终端执行：

```bash
pip install ultralytics opencv-python torch supervision pyqt5 pandas
```

---

## 5. 运行第一阶段程序

在项目根目录执行：

```bash
python main.py
```

你会看到：
- 顶部标题栏
- 左侧视频区
- 右侧记录表
- 底部按钮（开始检测 / 停止检测 / 导出Excel）

---

## 6. 一步一步解释“代码导入关系”（初学者重点）

### `main.py` 导入了什么？

- `from PyQt5.QtWidgets import QApplication`
  - 导入 Qt 应用对象，GUI 程序必须先有它。
- `from gui import SpeedDetectionGUI`
  - 从 `gui.py` 里导入主窗口类。

### `gui.py` 导入了什么？

- `import cv2`
  - 用于调用摄像头并获取视频帧。
- `from PyQt5.QtCore import Qt, QTimer`
  - `Qt` 用于对齐、缩放等常量；`QTimer` 用于定时刷新画面。
- `from PyQt5.QtGui import QImage, QPixmap`
  - 用于把 OpenCV 图像转换成 Qt 可显示图像。
- `from PyQt5.QtWidgets import ...`
  - 导入按钮、标签、布局、表格、消息框等控件。

---

## 7. 常见问题（导入/运行失败）

1. **报错：No module named PyQt5**
   - 说明当前解释器不是你的 `venv`，重新选择解释器。
2. **摄像头打不开**
   - 检查是否被微信/钉钉/浏览器占用。
   - Windows 隐私设置中确认允许桌面应用访问摄像头。
3. **点击开始后黑屏**
   - 可能是摄像头索引不是 `0`，后续可改成 `cv2.VideoCapture(1)` 测试。

---

## 8. 下一阶段计划

下一步我们会在当前 GUI 上接入：
1. YOLO 检测（car/bus/truck/motorcycle）
2. ByteTrack 跟踪并显示 ID
3. 实时测速和超速报警
4. Excel 违规记录导出
