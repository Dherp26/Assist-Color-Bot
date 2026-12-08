from PyQt5 import QtWidgets
from PyQt5 import QtCore
from PyQt5.QtWidgets import QMessageBox
from PyQt5.QtWidgets import *
from PyQt5.QtGui import *
from new_form import Ui_MainWindow
import sys, mss
from PIL import Image
import winsound, keyboard, serial, port_finder, win32api, configparser, _config as cfg, time, string, random

VK_LBUTTON = 1
VK_RBUTTON = 2
VK_MBUTTON = 4
VK_XBUTTON1 = 5
VK_XBUTTON2 = 6
VK_SHIFT = 16
VK_CONTROL = 17
VK_ALT = 18
VK_CAPS_LOCK = 20
VK_F1 = 112
VK_F2 = 113
VK_F3 = 114
VK_F4 = 115

config_key = cfg.KEY


def get_alpha(length):
    chars = string.ascii_letters + string.digits
    return "".join((random.choice(chars) for _ in range(length)))


KEY_MAP = {
    "Mouse 1": VK_LBUTTON,
    "Mouse 2": VK_RBUTTON,
    "Mouse 3": VK_MBUTTON,
    "Mouse 4": VK_XBUTTON1,
    "Mouse 5": VK_XBUTTON2,
    "Shift": VK_SHIFT,
    "Alt": VK_ALT,
    "Ctrl": VK_CONTROL,
    "Caps Lock": VK_CAPS_LOCK,
}


def get_key_state(key_name):
    if key_name in KEY_MAP:
        return win32api.GetKeyState(KEY_MAP[key_name])
    return 0


class MainWindow(QtWidgets.QMainWindow):

    def __init__(self):
        super(MainWindow, self).__init__()
        self.ui = Ui_MainWindow()
        self.ui.setupUi(self)
        self.setFixedSize(625, 525)
        self.setWindowTitle(get_alpha(12))
        self.myInit()
        self.ayarlariGuncelle()
        self.ui.btnGuncelle.clicked.connect(self.ayarlariGuncelle)
        self.onChanged()
        self.ui.TabWidget.currentChanged.connect(self.onChanged)
        self.ui.sliderMode1HizX.valueChanged.connect(self.printSender)
        self.ui.sliderMode1HizY.valueChanged.connect(self.printSender)
        self.ui.sliderMode2HizX.valueChanged.connect(self.printSender)
        self.ui.sliderMode2HizY.valueChanged.connect(self.printSender)
        self.ui.sliderAssistHizX.valueChanged.connect(self.printSender)
        self.ui.sliderAssistHizY.valueChanged.connect(self.printSender)
        self.ui.sliderSniperHizX.valueChanged.connect(self.printSender)
        self.ui.sliderSniperHizY.valueChanged.connect(self.printSender)

    def printSliderValue(self):
        self.ui.lblMode1HizX.setText("Speed X : " + str(self.ui.sliderMode1HizX.value()))
        self.ui.lblMode1HizY.setText("Speed Y : " + str(self.ui.sliderMode1HizY.value()))
        self.ui.lblMode2HizX.setText("Speed X : " + str(self.ui.sliderMode2HizX.value()))
        self.ui.lblMode2HizY.setText("Speed Y : " + str(self.ui.sliderMode2HizY.value()))
        self.ui.lblSniperHizX.setText("Speed X : " + str(self.ui.sliderSniperHizX.value()))
        self.ui.lblSniperHizY.setText("Speed Y : " + str(self.ui.sliderSniperHizY.value()))
        self.ui.lblAssistHizX.setText("Speed X : " + str(self.ui.sliderAssistHizX.value()))
        self.ui.lblAssistHizY.setText("Speed Y : " + str(self.ui.sliderAssistHizY.value()))

    def printSender(self):
        name = self.sender().objectName()
        value = str(self.sender().value())
        label_map = {
            "sliderMode1HizX": self.ui.lblMode1HizX,
            "sliderMode1HizY": self.ui.lblMode1HizY,
            "sliderMode2HizX": self.ui.lblMode2HizX,
            "sliderMode2HizY": self.ui.lblMode2HizY,
            "sliderSniperHizX": self.ui.lblSniperHizX,
            "sliderSniperHizY": self.ui.lblSniperHizY,
            "sliderAssistHizX": self.ui.lblAssistHizX,
            "sliderAssistHizY": self.ui.lblAssistHizY,
        }
        if name in label_map:
            axis = "Speed X : " if name.endswith("X") else "Speed Y : "
            label_map[name].setText(axis + value)

    def findMiddle(self):
        left = int(self.screen_width / 2 - 5)
        top = int(self.screen_height / 2 - 5)
        right = int(self.screen_width / 2 + 5)
        bottom = int(self.screen_height / 2 + 5)
        self.middlebox = (left, top, right, bottom)

    def _update_mode_params(self, hold_key_combo, fov_x_spin, fov_y_spin,
                            speed_x_slider, speed_y_slider, head_spin,
                            recoil_speed_spin=None, recoil_endpoint_spin=None):
        if recoil_endpoint_spin is not None:
            self.recoil_endpoint = recoil_endpoint_spin.value()
            self.recoil_rate = recoil_speed_spin.value()
        else:
            self.recoil_endpoint = 0
            self.recoil_rate = 0
        self.state = get_key_state(hold_key_combo.currentText())
        self.head_offset = head_spin.value()
        self.SENSX = 10 - float(speed_x_slider.value() / 10)
        self.SENSY = 10 - float(speed_y_slider.value() / 10)
        left = int(self.screen_width / 2 - fov_x_spin.value() / 2)
        top = int(self.screen_height / 2 - fov_y_spin.value() / 2)
        right = int(self.screen_width / 2 + fov_x_spin.value() / 2)
        bottom = int(self.screen_height / 2 + fov_y_spin.value() / 2)
        self.bbox = (left, top, right, bottom)

    def onChanged(self):
        self.assistStatusGuncelle()
        tab = self.ui.TabWidget.currentIndex()
        if tab == 0:
            self._update_mode_params(
                self.ui.comboMode1HoldKey,
                self.ui.spinMode1AlanX, self.ui.spinMode1AlanY,
                self.ui.sliderMode1HizX, self.ui.sliderMode1HizY,
                self.ui.spinMode1KafaOffs,
                self.ui.spinMode1SekmemeOrani, self.ui.spinMode1SekmemeOffs)
        elif tab == 1:
            self._update_mode_params(
                self.ui.comboMode2HoldKey,
                self.ui.spinMode2AlanX, self.ui.spinMode2AlanY,
                self.ui.sliderMode2HizX, self.ui.sliderMode2HizY,
                self.ui.spinMode2KafaOffs,
                self.ui.spinMode2SekmemeOrani, self.ui.spinMode2SekmemeOffs)
        elif tab == 2:
            self._update_mode_params(
                self.ui.comboSniperKey,
                self.ui.spinSniperAlanX, self.ui.spinSniperAlanY,
                self.ui.sliderSniperHizX, self.ui.sliderSniperHizY,
                self.ui.spinSniperKafaOffs)
        self.assistKey = get_key_state(self.ui.comboAssistKey.currentText())

    def ayarlariGuncelle(self):
        self.toggle_key = self.ui.comboOnOff.currentText()
        self.assistKey = get_key_state(self.ui.comboAssistKey.currentText())
        self.ASSISTKAFAOFFS = self.ui.spinAssistKafaOffs.value()
        self.ASSISTSENSX = 10 - float(self.ui.sliderAssistHizX.value() / 10)
        self.ASSISTSENSY = 10 - float(self.ui.sliderAssistHizY.value() / 10)
        left = int(self.screen_width / 2 - self.ui.spinAssistAlanX.value() / 2)
        top = int(self.screen_height / 2 - self.ui.spinAssistAlanY.value() / 2)
        right = int(self.screen_width / 2 + self.ui.spinAssistAlanX.value() / 2)
        bottom = int(self.screen_height / 2 + self.ui.spinAssistAlanY.value() / 2)
        self.assistbbox = (left, top, right, bottom)

        tab = self.ui.TabWidget.currentIndex()
        if tab == 0:
            self._update_mode_params(
                self.ui.comboMode1HoldKey,
                self.ui.spinMode1AlanX, self.ui.spinMode1AlanY,
                self.ui.sliderMode1HizX, self.ui.sliderMode1HizY,
                self.ui.spinMode1KafaOffs,
                self.ui.spinMode1SekmemeOrani, self.ui.spinMode1SekmemeOffs)
        if tab == 1:
            self._update_mode_params(
                self.ui.comboMode2HoldKey,
                self.ui.spinMode2AlanX, self.ui.spinMode2AlanY,
                self.ui.sliderMode2HizX, self.ui.sliderMode2HizY,
                self.ui.spinMode2KafaOffs,
                self.ui.spinMode2SekmemeOrani, self.ui.spinMode2SekmemeOffs)
        if tab == 2:
            self._update_mode_params(
                self.ui.comboSniperKey,
                self.ui.spinSniperAlanX, self.ui.spinSniperAlanY,
                self.ui.sliderSniperHizX, self.ui.sliderSniperHizY,
                self.ui.spinSniperKafaOffs)
        self.assistKey = get_key_state(self.ui.comboAssistKey.currentText())
        self.assistStatusGuncelle()
        self.port = self.ui.comboPort.currentText()
        try:
            self.ardu = serial.Serial(str(self.port), 115200)
        except:
            pass

        config = configparser.ConfigParser()
        config.read("config.ini")
        config.set("MODE1", "FovX", str(self.ui.spinMode1AlanX.value()))
        config.set("MODE1", "FovY", str(self.ui.spinMode1AlanY.value()))
        config.set("MODE1", "SpeedX", str(self.ui.sliderMode1HizX.value()))
        config.set("MODE1", "SpeedY", str(self.ui.sliderMode1HizY.value()))
        config.set("MODE1", "HeadOffs", str(self.ui.spinMode1KafaOffs.value()))
        config.set("MODE1", "RecoilSpeed", str(self.ui.spinMode1SekmemeOrani.value()))
        config.set("MODE1", "RecoilEndPoint", str(self.ui.spinMode1SekmemeOffs.value()))
        config.set("MODE1", "holdkey", str(self.ui.comboMode1HoldKey.currentText()))
        config.set("MODE2", "FovX", str(self.ui.spinMode2AlanX.value()))
        config.set("MODE2", "FovY", str(self.ui.spinMode2AlanY.value()))
        config.set("MODE2", "SpeedX", str(self.ui.sliderMode2HizX.value()))
        config.set("MODE2", "SpeedY", str(self.ui.sliderMode2HizY.value()))
        config.set("MODE2", "HeadOffs", str(self.ui.spinMode2KafaOffs.value()))
        config.set("MODE2", "RecoilSpeed", str(self.ui.spinMode2SekmemeOrani.value()))
        config.set("MODE2", "RecoilEndPoint", str(self.ui.spinMode2SekmemeOffs.value()))
        config.set("MODE2", "holdkey", str(self.ui.comboMode2HoldKey.currentText()))
        config.set("SNIPER", "FovX", str(self.ui.spinSniperAlanX.value()))
        config.set("SNIPER", "FovY", str(self.ui.spinSniperAlanY.value()))
        config.set("SNIPER", "SpeedX", str(self.ui.sliderSniperHizX.value()))
        config.set("SNIPER", "SpeedY", str(self.ui.sliderSniperHizY.value()))
        config.set("SNIPER", "HeadOffs", str(self.ui.spinSniperKafaOffs.value()))
        config.set("SNIPER", "holdkey", str(self.ui.comboSniperKey.currentText()))
        config.set("SNIPER", "autoshoot", str(self.ui.checkBoxSniper.isChecked()))
        config.set("ASSIST", "FovX", str(self.ui.spinAssistAlanX.value()))
        config.set("ASSIST", "FovY", str(self.ui.spinAssistAlanY.value()))
        config.set("ASSIST", "SpeedX", str(self.ui.sliderAssistHizX.value()))
        config.set("ASSIST", "SpeedY", str(self.ui.sliderAssistHizY.value()))
        config.set("ASSIST", "HeadOffs", str(self.ui.spinAssistKafaOffs.value()))
        config.set("ASSIST", "assistonoffkey", str(self.ui.comboAssistKey.currentText()))
        config.set("ASSIST", "assiststatus", str(self.assistStatus))
        self.toggle_key = self.ui.comboOnOff.currentText()
        config.set("SETTINGS", "OnOffKey", str(self.toggle_key))
        config.write(open("config.ini", "w"))

    def statusGuncelle(self):
        if self.run:
            self.ui.btnHileStatus.setStyleSheet("background-color: rgb(85, 255, 127);")
        else:
            self.ui.btnHileStatus.setStyleSheet("background-color: rgb(170, 0, 0);")

    def assistStatusGuncelle(self):
        if self.assistStatus:
            self.ui.btnAssistStatus.setStyleSheet("background-color: rgb(85, 255, 127);")
        else:
            self.ui.btnAssistStatus.setStyleSheet("background-color: rgb(170, 0, 0);")
        config = configparser.ConfigParser()
        config.read("config.ini")
        config.set("ASSIST", "assiststatus", str(self.assistStatus))
        config.write(open("config.ini", "w"))

    def cfgOku(self):
        config = configparser.ConfigParser()
        config.read("config.ini")
        self.ui.spinMode1AlanX.setValue(cfg.Mode1AlanX)
        self.ui.spinMode1AlanY.setValue(cfg.Mode1AlanY)
        self.ui.sliderMode1HizX.setValue(cfg.Mode1HizX)
        self.ui.sliderMode1HizY.setValue(cfg.Mode1HizY)
        self.ui.spinMode1SekmemeOrani.setValue(cfg.Mode1YayilmaOrani)
        self.ui.spinMode1SekmemeOffs.setValue(cfg.Mode1YayilmaNoktasi)
        self.ui.spinMode1KafaOffs.setValue(cfg.Mode1KafaOffs)
        self.ui.spinMode2AlanX.setValue(cfg.Mode2AlanX)
        self.ui.spinMode2AlanY.setValue(cfg.Mode2AlanY)
        self.ui.sliderMode2HizX.setValue(cfg.Mode2HizX)
        self.ui.sliderMode2HizY.setValue(cfg.Mode2HizY)
        self.ui.spinMode2SekmemeOrani.setValue(cfg.Mode2YayilmaOrani)
        self.ui.spinMode2SekmemeOffs.setValue(cfg.Mode2YayilmaNoktasi)
        self.ui.spinMode2KafaOffs.setValue(cfg.Mode2KafaOffs)
        self.ui.spinSniperAlanX.setValue(cfg.SniperAlanX)
        self.ui.spinSniperAlanY.setValue(cfg.SniperAlanY)
        self.ui.sliderSniperHizX.setValue(cfg.SniperHizX)
        self.ui.sliderSniperHizY.setValue(cfg.SniperHizY)
        self.ui.spinSniperKafaOffs.setValue(cfg.SniperKafaOffs)
        self.ui.checkBoxSniper.setChecked(cfg.SniperAutoShoot)
        self.ui.spinAssistAlanX.setValue(cfg.AssistAlanX)
        self.ui.spinAssistAlanY.setValue(cfg.AssistAlanY)
        self.ui.sliderAssistHizX.setValue(cfg.AssistHizX)
        self.ui.sliderAssistHizY.setValue(cfg.AssistHizY)
        self.ui.spinAssistKafaOffs.setValue(cfg.AssistKafaOffs)
        self.assistStatus = cfg.AssistStatus
        idx = self.ui.comboMode1HoldKey.findText(cfg.Mode1HoldKey, QtCore.Qt.MatchFixedString)
        if idx >= 0:
            self.ui.comboMode1HoldKey.setCurrentIndex(idx)
        idx = self.ui.comboMode2HoldKey.findText(cfg.Mode2HoldKey, QtCore.Qt.MatchFixedString)
        if idx >= 0:
            self.ui.comboMode2HoldKey.setCurrentIndex(idx)
        idx = self.ui.comboAssistKey.findText(cfg.AssistOnOffKey, QtCore.Qt.MatchFixedString)
        if idx >= 0:
            self.ui.comboAssistKey.setCurrentIndex(idx)
        idx = self.ui.comboSniperKey.findText(cfg.SniperHoldKey, QtCore.Qt.MatchFixedString)
        if idx >= 0:
            self.ui.comboSniperKey.setCurrentIndex(idx)
        idx = self.ui.comboOnOff.findText(cfg.OnOffKey, QtCore.Qt.MatchFixedString)
        if idx >= 0:
            self.ui.comboOnOff.setCurrentIndex(idx)

    def myInit(self):
        self.toggle_key = self.ui.comboOnOff.currentText()
        self.sct = mss.mss()
        self.monitor = self.sct.monitors[1]
        self.screen_width = self.monitor["width"]
        self.screen_height = self.monitor["height"]
        self.visible = True
        self.cfgOku()
        self.portTespit()
        self.printSliderValue()
        if self.port_list:
            self.ui.comboPort.addItems(self.port_list)
        else:
            self.ardu = False
            self.ui.comboPort.setDisabled(True)
        self.findMiddle()
        self.color_coords = []
        self.color_coords_y = []
        self.color_coords_assist = []
        self.color_coords_y_assist = []
        self.main_timer = QtCore.QTimer(self)
        self.main_timer.timeout.connect(self.anaMethod)
        self.main_timer.setInterval(1)
        self.main_timer.start()
        self.recoil_y = 0
        self.run = True

    def portTespit(self):
        self.port_list = port_finder.portuBul()

    def keyTespit(self):
        tab = self.ui.TabWidget.currentIndex()
        if tab == 0:
            self.state = get_key_state(self.ui.comboMode1HoldKey.currentText())
        if tab == 1:
            self.state = get_key_state(self.ui.comboMode2HoldKey.currentText())
        if tab == 2:
            self.state = get_key_state(self.ui.comboSniperKey.currentText())
        self.assistKey = get_key_state(self.ui.comboAssistKey.currentText())

    def renkDogrumu(self, pixel):
        (r, g, b) = pixel
        if g >= 190:
            return False
        if g >= 140:
            return abs(r - b) <= 8 and r - g >= 50 and b - g >= 50 and r >= 105 and b >= 105
        return abs(r - b) <= 13 and r - g >= 60 and b - g >= 60 and r >= 110 and b >= 100

    def assist(self):
        screenshot = self.sct.grab(self.assistbbox)
        img = Image.new('RGB', screenshot.size)
        pixels = list(zip(screenshot.raw[2::4], screenshot.raw[1::4], screenshot.raw[0::4]))
        idx = 0
        for y in range(img.size[1]):
            for x in range(img.size[0]):
                if self.renkDogrumu(pixels[idx]):
                    self.color_coords_assist.append((x, y))
                    self.color_coords_y_assist.append(y)
                idx += 1
        if self.color_coords_assist:
            first_y = int(*self.color_coords_y_assist[:1])
            last_x = 0
            for (cx, cy) in self.color_coords_assist:
                if cy == first_y:
                    last_x = cx
            (target_x, target_y) = (last_x, first_y)
            (abs_x, abs_y) = (target_x + self.assistbbox[0], target_y + self.assistbbox[1] + self.ASSISTKAFAOFFS)
            (delta_x, delta_y) = (self.screen_width / 2 - abs_x, self.screen_height / 2 - abs_y)
            (delta_x, delta_y) = (int(-delta_x), int(-delta_y))
            (delta_x, delta_y) = (self.screen_width / 2 - abs_x, self.screen_height / 2 - abs_y)
            (delta_x, delta_y) = (int(-delta_x), int(-delta_y))
            if 300 > delta_x > 70:
                delta_x = 70
                serial_x = int(delta_x / self.ASSISTSENSX * 1.8)
            if -70 > delta_x > -300:
                delta_x = -70
                serial_x = int(255 + delta_x / self.ASSISTSENSY)
            if 70 >= delta_x >= 0:
                serial_x = int(delta_x / self.ASSISTSENSX * 1.8)
            if -70 < delta_x < 0:
                serial_x = int(255 + delta_x / self.ASSISTSENSX)
            if delta_y >= 3:
                serial_y = int(delta_y / self.ASSISTSENSY)
            if delta_y < 3:
                serial_y = int(255 + delta_y / self.ASSISTSENSY)
            try:
                data = bytearray([serial_x, serial_y, 0])
                self.ardu.write(data)
            except:
                pass
        else:
            self.recoil_y = 0
        self.color_coords_assist.clear()
        self.color_coords_y_assist.clear()

    def anaMethod(self):
        self.keyTespit()
        try:
            if self.run:
                if self.state < 0:
                    screenshot = self.sct.grab(self.bbox)
                    img = Image.new('RGB', screenshot.size)
                    pixels = list(zip(screenshot.raw[2::4], screenshot.raw[1::4], screenshot.raw[0::4]))
                    idx = 0
                    for y in range(img.size[1]):
                        for x in range(img.size[0]):
                            if self.renkDogrumu(pixels[idx]):
                                self.color_coords.append((x, y))
                                self.color_coords_y.append(y)
                            idx += 1
                    if self.color_coords:
                        first_y = int(*self.color_coords_y[:1])
                        last_x = 0
                        for (cx, cy) in self.color_coords:
                            if cy == first_y:
                                last_x = cx
                        (target_x, target_y) = (last_x, first_y)
                        (abs_x, abs_y) = (target_x + self.bbox[0], target_y + self.bbox[1] + self.head_offset)
                        if self.state < 0:
                            if win32api.GetKeyState(VK_LBUTTON) < 0:
                                if self.recoil_y < self.recoil_endpoint:
                                    self.recoil_y += self.recoil_rate
                                    abs_y += self.recoil_y
                                elif self.recoil_y >= self.recoil_endpoint:
                                    abs_y += self.recoil_endpoint
                            else:
                                self.recoil_y = 0
                            (delta_x, delta_y) = (self.screen_width / 2 - abs_x, self.screen_height / 2 - abs_y)
                            (delta_x, delta_y) = (int(-delta_x), int(-delta_y))
                            (delta_x, delta_y) = (self.screen_width / 2 - abs_x, self.screen_height / 2 - abs_y)
                            (delta_x, delta_y) = (int(-delta_x), int(-delta_y))
                            if 500 > delta_x > 70:
                                delta_x = 70
                                serial_x = int(delta_x / self.SENSX * 1.8)
                            if -70 > delta_x > -500:
                                delta_x = -70
                                serial_x = int(255 + delta_x / self.SENSX)
                            if 70 > delta_x > 0:
                                serial_x = int(delta_x / self.SENSX * 1.8)
                            if -70 < delta_x < 0:
                                serial_x = int(255 + delta_x / self.SENSX)
                            if delta_y >= 3:
                                serial_y = int(delta_y / self.SENSY)
                            if delta_y < 3:
                                serial_y = int(255 + delta_y / self.SENSY)
                            try:
                                data = bytearray([serial_x, serial_y, 0])
                                self.ardu.write(data)
                            except:
                                pass
                            if self.ui.checkBoxSniper.isChecked() and self.ui.TabWidget.currentIndex() == 2:
                                screenshot = self.sct.grab(self.middlebox)
                                img = Image.new('RGB', screenshot.size)
                                pixels = list(zip(screenshot.raw[2::4], screenshot.raw[1::4], screenshot.raw[0::4]))
                                idx = 0
                                for y in range(img.size[1]):
                                    for x in range(img.size[0]):
                                        if self.renkDogrumu(pixels[idx]):
                                            try:
                                                data = bytearray([0, 0, 1])
                                                self.ardu.write(data)
                                            except:
                                                pass
                                            break
                                            time.sleep(0.5)
                                        idx += 1
                        else:
                            self.recoil_y = 0
                    self.color_coords.clear()
                    self.color_coords_y.clear()
                else:
                    self.recoil_y = 0
                    if self.assistStatus:
                        self.assist()
        except:
            pass
        if win32api.GetKeyState(VK_F1) < 0:
            winsound.Beep(555, 125)
            self.ui.TabWidget.setCurrentIndex(0)
            time.sleep(0.05)
        if win32api.GetKeyState(VK_F2) < 0:
            winsound.Beep(555, 125)
            winsound.Beep(555, 125)
            self.ui.TabWidget.setCurrentIndex(1)
            time.sleep(0.05)
        if win32api.GetKeyState(VK_F3) < 0:
            winsound.Beep(555, 125)
            winsound.Beep(555, 125)
            winsound.Beep(555, 125)
            self.ui.TabWidget.setCurrentIndex(2)
            time.sleep(0.05)
        if win32api.GetKeyState(VK_F4) < 0:
            self.ui.TabWidget.setCurrentIndex(3)
            time.sleep(0.05)
        if keyboard.is_pressed(self.toggle_key):
            self.run = not self.run
            if self.run:
                winsound.Beep(500, 250)
                winsound.Beep(600, 250)
            else:
                winsound.Beep(250, 250)
            self.statusGuncelle()
        if keyboard.is_pressed('end'):
            if self.visible:
                self.hide()
                self.visible = not self.visible
            else:
                self.show()
                self.visible = not self.visible
            time.sleep(0.05)
        if self.assistKey < 0:
            self.assistStatus = not self.assistStatus
            if self.assistStatus:
                winsound.Beep(500, 100)
                winsound.Beep(500, 100)
            else:
                winsound.Beep(333, 250)
            self.assistStatusGuncelle()
            time.sleep(0.2)


def main():
    app = QtWidgets.QApplication(sys.argv)
    window = MainWindow()
    window.show()
    sys.exit(app.exec_())


main()
