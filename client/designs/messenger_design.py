# -*- coding: utf-8 -*-


from PyQt5 import QtCore, QtGui, QtWidgets


class UiMessengerWindow(object):
    def setupUi(self, MessengerWindow):
        MessengerWindow.setObjectName("MessengerWindow")
        MessengerWindow.resize(906, 674)
        MessengerWindow.setMinimumSize(QtCore.QSize(0, 500))
        MessengerWindow.setStyleSheet("QMainWindow {\n"
"    background: white;\n"
"}\n"
"QScrollBar:vertical {\n"
"    border: none;\n"
"    background: white;\n"
"    width: 14px;\n"
"    margin: 15px 0 15px 0;\n"
"    border-radius: 0px;\n"
" }\n"
"\n"
"/*  HANDLE BAR VERTICAL */\n"
"QScrollBar::handle:vertical {    \n"
"    background-color: rgb(192, 192, 192);\n"
"    min-height: 30px;\n"
"    border-radius: 7px;\n"
"}\n"
"QScrollBar::handle:vertical:hover{    \n"
"    background-color: rgb(40,168,233);\n"
"}\n"
"QScrollBar::handle:vertical:pressed {    \n"
"    background-color: rgb(40,168,233);\n"
"}\n"
"\n"
"/* BTN TOP - SCROLLBAR */\n"
"QScrollBar::sub-line:vertical {\n"
"    border: none;\n"
"    background-color: rgb(192, 192, 192);\n"
"    height: 15px;\n"
"    border-top-left-radius: 7px;\n"
"    border-top-right-radius: 7px;\n"
"    subcontrol-position: top;\n"
"    subcontrol-origin: margin;\n"
"}\n"
"QScrollBar::sub-line:vertical:hover {    \n"
"    background-color: rgb(40,168,233);\n"
"}\n"
"QScrollBar::sub-line:vertical:pressed {    \n"
"    background-color: rgb(40,168,233);\n"
"}\n"
"\n"
"/* BTN BOTTOM - SCROLLBAR */\n"
"QScrollBar::add-line:vertical {\n"
"    border: none;\n"
"    background-color: rgb(192, 192, 192);\n"
"    height: 15px;\n"
"    border-bottom-left-radius: 7px;\n"
"    border-bottom-right-radius: 7px;\n"
"    subcontrol-position: bottom;\n"
"    subcontrol-origin: margin;\n"
"}\n"
"QScrollBar::add-line:vertical:hover {    \n"
"    background-color: rgb(40,168,233);\n"
"}\n"
"QScrollBar::add-line:vertical:pressed {    \n"
"    background-color:rgb(40,168,233);\n"
"}\n"
"\n"
"/* RESET ARROW */\n"
"QScrollBar::up-arrow:vertical, QScrollBar::down-arrow:vertical {\n"
"    background: none;\n"
"}\n"
"QScrollBar::add-page:vertical, QScrollBar::sub-page:vertical {\n"
"    background: none;\n"
"}")
        self.useless_main_layout = QtWidgets.QWidget(MessengerWindow)
        self.useless_main_layout.setObjectName("useless_main_layout")
        self.gridLayout_4 = QtWidgets.QGridLayout(self.useless_main_layout)
        self.gridLayout_4.setContentsMargins(0, 0, 0, 0)
        self.gridLayout_4.setSpacing(0)
        self.gridLayout_4.setObjectName("gridLayout_4")
        self.main_layout = QtWidgets.QGridLayout()
        self.main_layout.setSpacing(0)
        self.main_layout.setObjectName("main_layout")
        self.messages_and_send_layout = QtWidgets.QVBoxLayout()
        self.messages_and_send_layout.setSpacing(0)
        self.messages_and_send_layout.setObjectName("messages_and_send_layout")
        self.messages_area = QtWidgets.QScrollArea(self.useless_main_layout)
        self.messages_area.setMinimumSize(QtCore.QSize(500, 0))
        self.messages_area.setStyleSheet("background-color: white")
        self.messages_area.setWidgetResizable(True)
        self.messages_area.setObjectName("messages_area")
        self.useless_messages_layout = QtWidgets.QWidget()
        self.useless_messages_layout.setGeometry(QtCore.QRect(0, 0, 650, 626))
        self.useless_messages_layout.setObjectName("useless_messages_layout")
        self.gridLayout_2 = QtWidgets.QGridLayout(self.useless_messages_layout)
        self.gridLayout_2.setContentsMargins(0, 0, 0, 0)
        self.gridLayout_2.setSpacing(0)
        self.gridLayout_2.setObjectName("gridLayout_2")
        self.messages_area_layout = QtWidgets.QFormLayout()
        self.messages_area_layout.setLabelAlignment(QtCore.Qt.AlignLeading|QtCore.Qt.AlignLeft|QtCore.Qt.AlignVCenter)
        self.messages_area_layout.setFormAlignment(QtCore.Qt.AlignBottom|QtCore.Qt.AlignLeading|QtCore.Qt.AlignLeft)
        self.messages_area_layout.setSpacing(0)
        self.messages_area_layout.setObjectName("messages_area_layout")
        self.gridLayout_2.addLayout(self.messages_area_layout, 0, 0, 1, 1)
        self.messages_area.setWidget(self.useless_messages_layout)
        self.messages_and_send_layout.addWidget(self.messages_area)
        self.send_layout = QtWidgets.QHBoxLayout()
        self.send_layout.setSpacing(5)
        self.send_layout.setObjectName("send_layout")
        self.message_edit = QtWidgets.QLineEdit(self.useless_main_layout)
        self.message_edit.setMinimumSize(QtCore.QSize(0, 40))
        font = QtGui.QFont()
        font.setFamily("Roboto")
        font.setPointSize(14)
        self.message_edit.setFont(font)
        self.message_edit.setStyleSheet(" border-radius: 15px;\n"
"background-color: rgb(243, 243, 243);")
        self.message_edit.setObjectName("message_edit")
        self.send_layout.addWidget(self.message_edit)
        self.send_button = QtWidgets.QPushButton(self.useless_main_layout)
        self.send_button.setEnabled(True)
        sizePolicy = QtWidgets.QSizePolicy(QtWidgets.QSizePolicy.Fixed, QtWidgets.QSizePolicy.Fixed)
        sizePolicy.setHorizontalStretch(0)
        sizePolicy.setVerticalStretch(0)
        sizePolicy.setHeightForWidth(self.send_button.sizePolicy().hasHeightForWidth())
        self.send_button.setSizePolicy(sizePolicy)
        self.send_button.setMinimumSize(QtCore.QSize(40, 40))
        self.send_button.setMaximumSize(QtCore.QSize(40, 40))
        self.send_button.setStyleSheet("background-color: while;")
        self.send_button.setText("")
        icon = QtGui.QIcon()
        icon.addPixmap(QtGui.QPixmap("send.png"), QtGui.QIcon.Normal, QtGui.QIcon.On)
        self.send_button.setIcon(icon)
        self.send_button.setIconSize(QtCore.QSize(40, 40))
        self.send_button.setFlat(True)
        self.send_button.setObjectName("send_button")
        self.send_layout.addWidget(self.send_button)
        self.messages_and_send_layout.addLayout(self.send_layout)
        self.main_layout.addLayout(self.messages_and_send_layout, 0, 1, 1, 1)
        self.chats_and_search_frame = QtWidgets.QFrame(self.useless_main_layout)
        self.chats_and_search_frame.setMinimumSize(QtCore.QSize(250, 0))
        self.chats_and_search_frame.setMaximumSize(QtCore.QSize(250, 16777215))
        self.chats_and_search_frame.setFrameShape(QtWidgets.QFrame.StyledPanel)
        self.chats_and_search_frame.setFrameShadow(QtWidgets.QFrame.Raised)
        self.chats_and_search_frame.setObjectName("chats_and_search_frame")
        self.verticalLayout = QtWidgets.QVBoxLayout(self.chats_and_search_frame)
        self.verticalLayout.setContentsMargins(0, 0, 0, 0)
        self.verticalLayout.setSpacing(0)
        self.verticalLayout.setObjectName("verticalLayout")
        self.search_and_settings_layout = QtWidgets.QHBoxLayout()
        self.search_and_settings_layout.setContentsMargins(5, 5, 5, 5)
        self.search_and_settings_layout.setSpacing(0)
        self.search_and_settings_layout.setObjectName("search_and_settings_layout")
        self.settings_button = QtWidgets.QPushButton(self.chats_and_search_frame)
        self.settings_button.setMinimumSize(QtCore.QSize(40, 40))
        self.settings_button.setMaximumSize(QtCore.QSize(40, 40))
        self.settings_button.setText("")
        icon1 = QtGui.QIcon()
        icon1.addPixmap(QtGui.QPixmap("logout.png"), QtGui.QIcon.Normal, QtGui.QIcon.On)
        self.settings_button.setIcon(icon1)
        self.settings_button.setIconSize(QtCore.QSize(40, 40))
        self.settings_button.setFlat(True)
        self.settings_button.setObjectName("settings_button")
        self.search_and_settings_layout.addWidget(self.settings_button)
        self.login_search_edit = QtWidgets.QLineEdit(self.chats_and_search_frame)
        self.login_search_edit.setMinimumSize(QtCore.QSize(170, 30))
        self.login_search_edit.setMaximumSize(QtCore.QSize(170, 16777215))
        font = QtGui.QFont()
        font.setFamily("Roboto")
        font.setPointSize(14)
        self.login_search_edit.setFont(font)
        self.login_search_edit.setStyleSheet("border-radius: 15px;\n"
"background-color: rgb(243, 243, 243);")
        self.login_search_edit.setObjectName("login_search_edit")
        self.search_and_settings_layout.addWidget(self.login_search_edit)
        self.verticalLayout.addLayout(self.search_and_settings_layout)
        self.chats_area = QtWidgets.QScrollArea(self.chats_and_search_frame)
        self.chats_area.setMinimumSize(QtCore.QSize(250, 0))
        self.chats_area.setMaximumSize(QtCore.QSize(250, 16777215))
        self.chats_area.setStyleSheet("background-color: white")
        self.chats_area.setHorizontalScrollBarPolicy(QtCore.Qt.ScrollBarAlwaysOff)
        self.chats_area.setWidgetResizable(True)
        self.chats_area.setObjectName("chats_area")
        self.chats_useless_layout = QtWidgets.QWidget()
        self.chats_useless_layout.setGeometry(QtCore.QRect(0, 0, 250, 618))
        self.chats_useless_layout.setMinimumSize(QtCore.QSize(250, 0))
        self.chats_useless_layout.setMaximumSize(QtCore.QSize(250, 16777215))
        self.chats_useless_layout.setObjectName("chats_useless_layout")
        self.gridLayout_3 = QtWidgets.QGridLayout(self.chats_useless_layout)
        self.gridLayout_3.setContentsMargins(0, 0, 0, 0)
        self.gridLayout_3.setSpacing(0)
        self.gridLayout_3.setObjectName("gridLayout_3")
        self.chats_layout = QtWidgets.QFormLayout()
        self.chats_layout.setSpacing(0)
        self.chats_layout.setObjectName("chats_layout")
        self.gridLayout_3.addLayout(self.chats_layout, 0, 0, 1, 1)
        self.chats_area.setWidget(self.chats_useless_layout)
        self.verticalLayout.addWidget(self.chats_area)
        self.main_layout.addWidget(self.chats_and_search_frame, 0, 0, 1, 1)
        self.gridLayout_4.addLayout(self.main_layout, 0, 0, 1, 1)
        MessengerWindow.setCentralWidget(self.useless_main_layout)

        self.retranslateUi(MessengerWindow)
        QtCore.QMetaObject.connectSlotsByName(MessengerWindow)

    def retranslateUi(self, MessengerWindow):
        _translate = QtCore.QCoreApplication.translate
        MessengerWindow.setWindowTitle(_translate("MessengerWindow", "Messenger"))
