from logic import Logic
from PyQt6 import QtWidgets
import sys
def main():
    app = QtWidgets.QApplication(sys.argv)
    ui = Logic()
    ui.show()
    sys.exit(app.exec())

if __name__ == "__main__":
    main()

