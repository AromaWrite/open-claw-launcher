from command_tree import CommandTree
from command_executor import CommandExecutor

from PySide6.QtWidgets import (
    QApplication,
    QMainWindow,
    QWidget,
    QHBoxLayout,
    QVBoxLayout,
    QTreeWidget,
    QTextEdit,
    QPushButton,
    QLineEdit,
    QGroupBox,
    QHeaderView
)

from PySide6.QtCore import Qt


class OpenClawLauncher(QMainWindow):

    def __init__(self):
        super().__init__()

        self.setWindowTitle("OpenClaw Launcher")
        self.resize(1200, 800)

        self.init_ui()

        # 加载命令树
        self.command_tree = CommandTree(self.tree)
        self.command_tree.load()

        # 命令执行器
        self.executor = CommandExecutor(self.console)

        # 信号绑定
        self.tree.itemSelectionChanged.connect(
            self.item_selected
        )

        self.copy_btn.clicked.connect(
            self.copy_command
        )

        self.run_btn.clicked.connect(
            self.run_command
        )


    def init_ui(self):

        central = QWidget()
        self.setCentralWidget(central)

        main_layout = QHBoxLayout()
        central.setLayout(main_layout)


        # ==========================
        # 左侧命令树
        # ==========================

        left_layout = QVBoxLayout()


        self.search_box = QLineEdit()
        self.search_box.setPlaceholderText(
            "🔍 搜索命令..."
        )


        self.tree = QTreeWidget()


        # 两列
        self.tree.setColumnCount(2)


        self.tree.setHeaderLabels([
            "命令",
            "说明"
        ])


        # 固定列宽
        self.tree.setColumnWidth(
            0,
            220
        )

        self.tree.setColumnWidth(
            1,
            400
        )


        # 防止点击后自动调整
        header = self.tree.header()

        header.setStretchLastSection(False)

        header.setSectionResizeMode(
            0,
            QHeaderView.Fixed
        )

        header.setSectionResizeMode(
            1,
            QHeaderView.Fixed
        )


        self.tree.setUniformRowHeights(True)


        left_layout.addWidget(
            self.search_box
        )

        left_layout.addWidget(
            self.tree
        )



        # ==========================
        # 右侧
        # ==========================


        right_layout = QVBoxLayout()



        command_group = QGroupBox(
            "命令"
        )


        command_layout = QVBoxLayout()



        self.command_preview = QTextEdit()

        self.command_preview.setReadOnly(
            True
        )


        command_layout.addWidget(
            self.command_preview
        )



        button_layout = QHBoxLayout()


        self.copy_btn = QPushButton(
            "📋 复制命令"
        )

        self.run_btn = QPushButton(
            "▶ 执行"
        )


        button_layout.addWidget(
            self.copy_btn
        )

        button_layout.addWidget(
            self.run_btn
        )


        command_layout.addLayout(
            button_layout
        )


        command_group.setLayout(
            command_layout
        )




        # Console

        console_group = QGroupBox(
            "Console"
        )


        console_layout = QVBoxLayout()


        self.console = QTextEdit()

        self.console.setReadOnly(
            True
        )


        console_layout.addWidget(
            self.console
        )


        console_group.setLayout(
            console_layout
        )



        right_layout.addWidget(
            command_group
        )

        right_layout.addWidget(
            console_group
        )



        main_layout.addLayout(
            left_layout,
            2
        )


        main_layout.addLayout(
            right_layout,
            5
        )



    # ==========================
    # 选择命令
    # ==========================

    def item_selected(self):

        items = self.tree.selectedItems()


        if not items:
            return


        item = items[0]


        command = item.data(
            0,
            Qt.UserRole
        )


        if command:

            self.command_preview.setPlainText(
                command
            )


        # 强制保持列宽
        self.tree.setColumnWidth(
            0,
            220
        )

        self.tree.setColumnWidth(
            1,
            400
        )



    # ==========================
    # 复制
    # ==========================

    def copy_command(self):

        command = self.command_preview.toPlainText()


        if not command:
            return


        QApplication.clipboard().setText(
            command
        )


        self.console.append(
            "✔ 已复制命令"
        )



    # ==========================
    # 执行
    # ==========================

    def run_command(self):

        command = self.command_preview.toPlainText()


        if not command:
            return


        self.executor.execute(
            command
        )