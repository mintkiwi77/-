from PyQt6.QtWidgets import QWidget, QLineEdit, QPushButton, QLabel, QVBoxLayout

class CalculatorApp(QWidget):
    """
    두 개의 숫자를 입력받아 덧셈 결과를 보여주는 PyQt 애플리케이션 클래스.
    """
    def __init__(self):
        super().__init__()
        self.initUI()

    def initUI(self):
        """
        사용자 인터페이스(UI)를 초기화하고 설정합니다.
        """
        self.setWindowTitle('덧셈 계산기')

        # 수직 레이아웃 생성
        layout = QVBoxLayout()

        # 첫 번째 숫자 입력 필드
        self.input1 = QLineEdit(self)
        self.input1.setPlaceholderText('첫 번째 숫자를 입력하세요')
        layout.addWidget(self.input1)

        # 두 번째 숫자 입력 필드
        self.input2 = QLineEdit(self)
        self.input2.setPlaceholderText('두 번째 숫자를 입력하세요')
        layout.addWidget(self.input2)

        # 계산 버튼
        self.button = QPushButton('add', self)
        layout.addWidget(self.button)

        # 결과 표시 레이블
        self.result_label = QLabel('result: ', self)
        layout.addWidget(self.result_label)

        # 윈도우에 레이아웃 설정
        self.setLayout(layout)

        # 버튼의 'clicked' 시그널을 calculate_sum 메서드(슬롯)에 연결
        self.button.clicked.connect(self.calculate_sum)

        # 윈도우 크기와 위치 설정
        self.setGeometry(300, 300, 300, 200)

    def calculate_sum(self):
        """
        입력 필드의 값을 가져와 덧셈을 수행하고 결과를 레이블에 표시합니다.
        """
        try:
            num1 = float(self.input1.text())
            num2 = float(self.input2.text())
            result = num1 + num2
            self.result_label.setText(f'결과: {result}')
        except ValueError:
            self.result_label.setText('결과: 유효한 숫자를 입력하세요.')