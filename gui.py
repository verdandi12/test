import sys
import cv2
from PyQt5.QtCore import Qt, QTimer
from PyQt5.QtGui import QImage, QPixmap
from PyQt5.QtWidgets import (
    QWidget,
    QVBoxLayout,
    QHBoxLayout,
    QLabel,
    QPushButton,
    QTableWidget,
    QTableWidgetItem,
    QMessageBox,
)


class SpeedDetectionGUI(QWidget):
    """第一阶段 GUI：只实现摄像头预览与基础控制。"""

    def __init__(self):
        super().__init__()

        # 窗口基础设置
        self.setWindowTitle("YOLOv12 超速检测管理系统 - 第一阶段")
        self.resize(1200, 720)

        # 摄像头和定时器对象（开始检测时才真正初始化摄像头）
        self.cap = None
        self.timer = QTimer(self)
        self.timer.timeout.connect(self.update_frame)

        # 初始化 UI
        self.init_ui()

    def init_ui(self):
        """搭建界面布局。"""
        main_layout = QVBoxLayout()

        # 顶部标题
        self.title_label = QLabel("YOLOv12 超速检测管理系统")
        self.title_label.setAlignment(Qt.AlignCenter)
        self.title_label.setStyleSheet("font-size: 24px; font-weight: bold; padding: 10px;")
        main_layout.addWidget(self.title_label)

        # 中间区域：左视频 + 右表格
        center_layout = QHBoxLayout()

        # 左侧视频显示区
        self.video_label = QLabel("点击“开始检测”打开摄像头")
        self.video_label.setAlignment(Qt.AlignCenter)
        self.video_label.setStyleSheet("background-color: #202020; color: white; border: 1px solid #666;")
        self.video_label.setMinimumSize(800, 500)
        center_layout.addWidget(self.video_label, 2)

        # 右侧违规记录表（第一阶段先放空表结构）
        self.record_table = QTableWidget()
        self.record_table.setColumnCount(4)
        self.record_table.setHorizontalHeaderLabels(["时间", "车辆ID", "速度(km/h)", "截图路径"])
        self.record_table.setRowCount(0)
        center_layout.addWidget(self.record_table, 1)

        main_layout.addLayout(center_layout)

        # 底部按钮区
        button_layout = QHBoxLayout()

        self.start_button = QPushButton("开始检测")
        self.stop_button = QPushButton("停止检测")
        self.export_button = QPushButton("导出Excel")

        self.start_button.clicked.connect(self.start_detection)
        self.stop_button.clicked.connect(self.stop_detection)
        self.export_button.clicked.connect(self.export_excel_placeholder)

        button_layout.addWidget(self.start_button)
        button_layout.addWidget(self.stop_button)
        button_layout.addWidget(self.export_button)

        main_layout.addLayout(button_layout)

        self.setLayout(main_layout)

    def start_detection(self):
        """打开摄像头并开始刷新画面。"""
        if self.cap is None:
            self.cap = cv2.VideoCapture(0)

        if not self.cap.isOpened():
            QMessageBox.critical(self, "错误", "无法打开摄像头，请检查设备或权限。")
            return

        # 约 30 FPS 刷新
        self.timer.start(33)

    def stop_detection(self):
        """停止刷新并释放摄像头。"""
        if self.timer.isActive():
            self.timer.stop()

        if self.cap is not None:
            self.cap.release()
            self.cap = None

        self.video_label.setText("检测已停止")

    def update_frame(self):
        """读取摄像头帧并显示到 QLabel。"""
        if self.cap is None:
            return

        ret, frame = self.cap.read()
        if not ret:
            return

        # OpenCV BGR -> Qt RGB
        rgb_frame = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
        h, w, ch = rgb_frame.shape
        bytes_per_line = ch * w

        qt_image = QImage(rgb_frame.data, w, h, bytes_per_line, QImage.Format_RGB888)
        pixmap = QPixmap.fromImage(qt_image)

        # 按 QLabel 大小等比缩放显示
        scaled_pixmap = pixmap.scaled(
            self.video_label.width(),
            self.video_label.height(),
            Qt.KeepAspectRatio,
            Qt.SmoothTransformation,
        )
        self.video_label.setPixmap(scaled_pixmap)

    def export_excel_placeholder(self):
        """第一阶段占位：后续接入 pandas 导出。"""
        QMessageBox.information(self, "提示", "第一阶段暂未接入导出功能，后续阶段实现。")

    def closeEvent(self, event):
        """窗口关闭时，确保释放摄像头资源。"""
        self.stop_detection()
        event.accept()
