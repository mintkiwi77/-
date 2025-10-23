import sys
from PyQt6.QtWidgets import QApplication
from UI import CalculatorApp  # ui.py 파일에서 CalculatorApp 클래스를 가져옵니다.

def main():
    """
    애플리케이션을 생성하고 실행합니다.
    """
    app = QApplication(sys.argv)
    ex = CalculatorApp()  # UI 인스턴스 생성
    ex.show()             # UI를 화면에 표시
    sys.exit(app.exec())

if __name__ == '__main__':
    main()
