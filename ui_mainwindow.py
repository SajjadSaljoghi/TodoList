# -*- coding: utf-8 -*-

################################################################################
## Form generated from reading UI file 'ui_mainwindow.ui'
##
## Created by: Qt User Interface Compiler version 6.10.0
##
## WARNING! All changes made in this file will be lost when recompiling UI file!
################################################################################

from PySide6.QtCore import (QCoreApplication, QDate, QDateTime, QLocale,
    QMetaObject, QObject, QPoint, QRect,
    QSize, QTime, QUrl, Qt)
from PySide6.QtGui import (QBrush, QColor, QConicalGradient, QCursor,
    QFont, QFontDatabase, QGradient, QIcon,
    QImage, QKeySequence, QLinearGradient, QPainter,
    QPalette, QPixmap, QRadialGradient, QTransform)
from PySide6.QtWidgets import (QApplication, QGridLayout, QGroupBox, QHBoxLayout,
    QLineEdit, QMainWindow, QPushButton, QSizePolicy,
    QStatusBar, QVBoxLayout, QWidget)

class Ui_MainWindow(object):
    def setupUi(self, MainWindow):
        if not MainWindow.objectName():
            MainWindow.setObjectName(u"MainWindow")
        MainWindow.setWindowModality(Qt.WindowModality.ApplicationModal)
        MainWindow.resize(263, 361)
        sizePolicy = QSizePolicy(QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Expanding)
        sizePolicy.setHorizontalStretch(0)
        sizePolicy.setVerticalStretch(0)
        sizePolicy.setHeightForWidth(MainWindow.sizePolicy().hasHeightForWidth())
        MainWindow.setSizePolicy(sizePolicy)
        MainWindow.setLayoutDirection(Qt.LayoutDirection.RightToLeft)
        self.centralwidget = QWidget(MainWindow)
        self.centralwidget.setObjectName(u"centralwidget")
        self.verticalLayout_2 = QVBoxLayout(self.centralwidget)
        self.verticalLayout_2.setObjectName(u"verticalLayout_2")
        self.groupBox = QGroupBox(self.centralwidget)
        self.groupBox.setObjectName(u"groupBox")
        sizePolicy1 = QSizePolicy(QSizePolicy.Policy.Expanding, QSizePolicy.Policy.Fixed)
        sizePolicy1.setHorizontalStretch(0)
        sizePolicy1.setVerticalStretch(0)
        sizePolicy1.setHeightForWidth(self.groupBox.sizePolicy().hasHeightForWidth())
        self.groupBox.setSizePolicy(sizePolicy1)
        self.horizontalLayout = QHBoxLayout(self.groupBox)
        self.horizontalLayout.setObjectName(u"horizontalLayout")
        self.lineEdit_newTask = QLineEdit(self.groupBox)
        self.lineEdit_newTask.setObjectName(u"lineEdit_newTask")
        sizePolicy1.setHeightForWidth(self.lineEdit_newTask.sizePolicy().hasHeightForWidth())
        self.lineEdit_newTask.setSizePolicy(sizePolicy1)

        self.horizontalLayout.addWidget(self.lineEdit_newTask)

        self.pushButton_newTask = QPushButton(self.groupBox)
        self.pushButton_newTask.setObjectName(u"pushButton_newTask")
        sizePolicy1.setHeightForWidth(self.pushButton_newTask.sizePolicy().hasHeightForWidth())
        self.pushButton_newTask.setSizePolicy(sizePolicy1)
        self.pushButton_newTask.setMaximumSize(QSize(50, 16777215))
        self.pushButton_newTask.setIconSize(QSize(16, 16))

        self.horizontalLayout.addWidget(self.pushButton_newTask)


        self.verticalLayout_2.addWidget(self.groupBox)

        self.gridLayout_Tasks = QGridLayout()
        self.gridLayout_Tasks.setObjectName(u"gridLayout_Tasks")

        self.verticalLayout_2.addLayout(self.gridLayout_Tasks)

        MainWindow.setCentralWidget(self.centralwidget)
        self.statusbar = QStatusBar(MainWindow)
        self.statusbar.setObjectName(u"statusbar")
        MainWindow.setStatusBar(self.statusbar)

        self.retranslateUi(MainWindow)

        QMetaObject.connectSlotsByName(MainWindow)
    # setupUi

    def retranslateUi(self, MainWindow):
        MainWindow.setWindowTitle(QCoreApplication.translate("MainWindow", u"Todo List", None))
        self.pushButton_newTask.setText(QCoreApplication.translate("MainWindow", u"+", None))
    # retranslateUi

