import json
from pathlib import Path

from PySide6.QtCore import Qt
from PySide6.QtWidgets import QTreeWidgetItem


class CommandTree:

    def __init__(self, tree_widget):
        self.tree = tree_widget
        self.commands = {}

    def load(self):
        """
        加载 commands.json
        """

        base_dir = Path(__file__).parent
        file = base_dir / "data" / "commands.json"

        with open(file, "r", encoding="utf-8") as f:
            self.commands = json.load(f)

        self.build()

    def build(self):

        self.tree.clear()

        for category, items in self.commands.items():

            # 分类
            parent = QTreeWidgetItem()

            parent.setText(0, category)
            parent.setFirstColumnSpanned(True)

            font = parent.font(0)
            font.setBold(True)

            parent.setFont(0, font)

            self.tree.addTopLevelItem(parent)

            # 子命令
            for item in items:

                name = item["name"]
                title = item["title"]
                command = item["command"]

                icon = self.get_icon(name)

                child = QTreeWidgetItem()

                child.setText(0, f"{icon} {name}")
                child.setText(1, title)

                # 保存真正命令
                child.setData(0, Qt.UserRole, command)

                parent.addChild(child)

        self.tree.expandAll()

    def get_icon(self, name: str):

        name = name.lower()

        mapping = {

            "start": "▶",
            "stop": "■",
            "restart": "🔄",
            "status": "📊",
            "logs": "📜",

            "list": "📋",
            "add": "➕",
            "delete": "❌",
            "remove": "❌",

            "search": "🔍",
            "open": "🌐",
            "run": "⚡",

            "setup": "🛠",
            "configure": "⚙",
            "config": "⚙",

            "init": "📦",
            "doctor": "🩺",

            "login": "🔑",
            "logout": "🚪",

            "dashboard": "📈",

            "health": "💚",
            "sessions": "💬",

            "approve": "✅",
            "reject": "⛔",

            "enable": "🟢",
            "disable": "🔴",

            "index": "📚",

            "agent": "🤖",

            "memory": "🧠",

            "browser": "🌍"
        }

        return mapping.get(name, "•")