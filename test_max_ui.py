import sys
import unittest
from unittest.mock import MagicMock

# Mocking pymxs before importing the script
mock_pymxs = MagicMock()
sys.modules['pymxs'] = mock_pymxs
mock_pymxs.runtime.windows.getMAXHWND.return_value = 12345

# Mocking QWidget.find to avoid issues in non-GUI environment
from PySide2 import QtWidgets, QtCore
QtWidgets.QWidget.find = MagicMock(return_value=None)

from max_ai_copilot import MaxAICopilot

class TestMaxAICopilot(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.app = QtWidgets.QApplication.instance()
        if not cls.app:
            cls.app = QtWidgets.QApplication(sys.argv)

    def setUp(self):
        self.window = MaxAICopilot()

    def test_ui_elements(self):
        self.assertIsInstance(self.window.chat_history, QtWidgets.QTextEdit)
        self.assertTrue(self.window.chat_history.isReadOnly())
        self.assertIsInstance(self.window.input_field, QtWidgets.QLineEdit)
        self.assertIsInstance(self.window.send_button, QtWidgets.QPushButton)
        self.assertEqual(self.window.send_button.text(), "Send")

    def test_send_message_logic(self):
        test_text = "Hello 3ds Max!"
        self.window.input_field.setText(test_text)

        # Manually trigger the send_message function
        self.window.send_message()

        # Check if chat history contains the text
        history_content = self.window.chat_history.toPlainText()
        self.assertIn("User:", history_content)
        self.assertIn(test_text, history_content)

        # Check if input field is cleared
        self.assertEqual(self.window.input_field.text(), "")

    def test_empty_message(self):
        self.window.input_field.setText("")
        self.window.send_message()

        # History should remain empty (or at least not contain "User:")
        self.assertNotIn("User:", self.window.chat_history.toPlainText())

if __name__ == "__main__":
    unittest.main()
