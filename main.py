import sys
from PyQt5.QtWidgets import QApplication
from gui import SpeedDetectionGUI


def main():
    app = QApplication(sys.argv)
    window = SpeedDetectionGUI()
    window.show()
    sys.exit(app.exec_())


if __name__ == "__main__":
    main()
