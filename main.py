import sys
from functools import partial
from PySide6.QtCore import Qt
from PySide6.QtWidgets import QApplication,QMainWindow,QMessageBox
from PySide6.QtWidgets import QCheckBox,QPushButton,QLineEdit
from ui_mainwindow import Ui_MainWindow
from database import Database

class Main(QMainWindow):
    def __init__(self):
        super().__init__()
        self.ui = Ui_MainWindow()
        self.ui.setupUi(self)
        self.database = Database("todolist_DB.db")
        self.add_task()
        self.ui.pushButton_newTask.clicked.connect(self.new_task)
        self.isEditTask = False
        self.textEditTask = ""
        self.id = 0
    
    def keyPressEvent(self, event):
        if event.key() == Qt.Key.Key_Return and self.isEditTask == True:
            result = self.findChild(QLineEdit, "LineEdit_")
            self.textEditTask = result.text()
            self.task_edit()
            
    def delete(self,id):
        reply = QMessageBox.question(
            self,
            "Delete Task",
            "Do You Want to delete this task ?",
            QMessageBox.Yes | QMessageBox.No
        )
        if reply == QMessageBox.Yes:
            result = self.database.Delete("task",id)
            if result == True:
                QMessageBox.information(self,"Delete","Task deleted!")
                self.add_task()
    
    def task_edit(self):
        result = self.database.Update("task","title",self.textEditTask,self.id)
        if result == True:
            QMessageBox.information(self,"Edit","Task edited!")
            self.add_task()
            self.id = 0
            self.isEditTask = False
            le_ = self.findChild(QLineEdit, "LineEdit_")
            ch_ = self.findChild(QCheckBox, "CheckBox_")
            le_.setText("")
            le_.hide()
            ch_.setText(self.textEditTask)
            ch_.show()
            self.textEditTask = ""

    def clear_layout(self, layout):
        while layout.count() > 0:
            item = layout.takeAt(0)
            widget = item.widget()
            if widget:
                widget.deleteLater()

    def add_task(self):
        self.clear_layout(self.ui.gridLayout_Tasks)
        self.tasks = self.database.SelectAllData("Task")
        self.task_count = len(self.tasks)
        for i in range(self.task_count):
            task_title = QCheckBox()
            task_delete = QPushButton()
            task_edit = QPushButton()
            text_edit = QLineEdit()
            text_edit.hide()
            text_edit.setMinimumWidth(200)
            text_edit.setObjectName("LineEdit")
            task_title.setText(str(self.tasks[i][1]))
            task_title.setObjectName("CheckBox")
            if self.tasks[i][2] == 1:
                font = task_title.font()
                task_title.setChecked(True)
                font.setStrikeOut(True)
                task_title.setFont(font)
            task_delete.setText("❌")
            task_edit.setText("📝")
            self.ui.gridLayout_Tasks.addWidget(task_title,i,0)
            self.ui.gridLayout_Tasks.addWidget(text_edit,i,1)
            self.ui.gridLayout_Tasks.addWidget(task_delete,i,2)
            self.ui.gridLayout_Tasks.addWidget(task_edit,i,3)
            task_delete.clicked.connect(partial(self.delete,self.tasks[i][0]))
            task_edit.clicked.connect(partial(self.edit
                                              ,self.tasks[i][0]
                                              ,text_edit,
                                              task_title))
            task_title.stateChanged.connect(partial(self.checkbox_changed, task_title ,self.tasks[i][0]))

    def checkbox_changed(self, checkbox , id , state):
        font = checkbox.font()
        if checkbox.isChecked():
            font.setStrikeOut(True)
            self.database.Update_integer_value("task","is_done",1,id)
        else:
            font.setStrikeOut(False)
            self.database.Update_integer_value("task","is_done",0,id)
        checkbox.setFont(font)

    def edit(self,id,text_edit,task_title):
        QMessageBox.information(self,"Edit","You Can Edit this Task by Press Enter key ....")
        self.isEditTask = True
        text_edit.setObjectName("LineEdit_")
        task_title.setObjectName("CheckBox_")
        text_edit.show()
        text_edit.setFocus()
        text_edit.setText(task_title.text())
        task_title.hide()
        self.id = id

    def new_task(self):
        value = self.ui.lineEdit_newTask.text()
        if value == "":
            QMessageBox.critical(self,"Title","Task Must be have a title ....")
            return
        result = self.database.Insert_1_Column("task","title",value)
        if result == True:
            QMessageBox.information(self,"Title","Task saved in database!")
            self.add_task()
            self.ui.lineEdit_newTask.setText("")
        else:
            QMessageBox.critical(self,"Title","Eror When Insert to database!")

app = QApplication(sys.argv)
main = Main()
main.show()
app.exec()