import sys
from PySide6.QtWidgets import QApplication
from launcher import OpenClawLauncher


def main():
    app = QApplication(sys.argv)

    window = OpenClawLauncher()
    window.show()

    sys.exit(app.exec())


if __name__ == "__main__":
    main()