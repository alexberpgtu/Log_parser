import os, time
import configparser
from datetime import datetime

config = configparser.ConfigParser()  # создаём объекта парсера
config.read('settings.ini')

year = config.get("Settings", "year")
month = config.get("Settings", "month")
day = config.get("Settings", "day")
hours = config.get("Settings", "hours")
minutes = config.get("Settings", "minutes")

dt_string = f'{year}-{month}-{day} {hours}:{minutes}:00'
print(dt_string)
now2 = datetime.strptime(dt_string, "%Y-%m-%d %H:%M:%S")
print(now2, type(now2))
timestamp = now2.timestamp()
print(timestamp)
class Main:

    Image = 0
    GSM = 0
    GSMAnt = 0
    GPS = 0
    GPSAnt = 0
    GPSValid = 0
    Accel = 0
    Bat = 0
    BatCharge = 0
    BBMemory = 0
    ERAMMemory = 0
    TrackMemory = 0
    AccProfMemory = 0
    ExtPwr = 0
    ERAKey = 0
    Microphone = 0
    Speaker = 0
    Amp = 0
    Codec = 0
    LedR = 0
    LedG = 0
    LedB = 0
    Other = 0
    AudioDiagExt = 0

    def selftest_finder(self):

        path = 'selftest_Logs.log'
        all_file = []
        with open(path, 'rb') as file:

            file.seek(12)
                    # Операции с файлом
            try:
                bytes_st = file.read()
                string = bytes_st.decode('utf-8')

                #print(bytes_st, type(bytes_st))
                print()
                #print(string, type(string))
                k = 0
                while True:
                    onestring_ = string[string.find('[') + 1:]
                    onestring = onestring_[:onestring_.find('[')]
                    #print(onestring, '  < -- ')                                       # вывод строки с результатами самотестирования
                    #Main.self_count(self, onestring)
                    therest = string[string.find('AdcLebBl') + 10:]
                    #print()
                    string = therest
                    #print(string)

                    # Условие подсчета аварий в функции self_count только в случае, если timestamp >= заданному в settigs

                    current_timestamp = float(onestring[:onestring.find(']')])
                    #print(current_timestamp)
                    if current_timestamp >= timestamp:

                        Main.self_count(self, onestring)
                        k += 1

                    if 'Image:' not in string:
                        #print(string)
                        break

                self_list = [Main.Image, Main.GSM, Main.GSMAnt, Main.GPS, Main.GPSAnt, Main.GPSValid, Main.Accel,
                             Main.Bat,
                             Main.BatCharge, Main.BBMemory, Main.ERAMMemory, Main.TrackMemory,
                             Main.AccProfMemory, Main.ExtPwr, Main.ERAKey, Main.Microphone, Main.Speaker, Main.Amp,
                             Main.Codec, Main.LedR,
                             Main.LedG, Main.LedB, Main.Other, Main.AudioDiagExt]
                total = sum(self_list)
                print('Total Errors: ', total)
                print()
                print('Image: ', Main.Image, '\r\nGSM: ', Main.GSM, '\r\nGSMAnt: ', Main.GSMAnt, '\r\nGPS: ', Main.GPS,
                      '\r\nGPSAnt: ', Main.GPSAnt, '\r\nGPSValid: ', Main.GPSValid, '\r\nAccel: ', Main.Accel,
                      '\r\nBat: ', Main.Bat,
                      '\r\nBatCharge: ', Main.BatCharge, '\r\nBBMemory: ', Main.BBMemory, '\r\nERAMMemory: ',
                      Main.ERAMMemory, '\r\nTrackMemory: ', Main.TrackMemory
                      , '\r\nAccProfMemory: ', Main.AccProfMemory, '\r\nExtPwr: ', Main.ExtPwr, '\r\nERAKey: ',
                      Main.ERAKey, '\r\nMicrophone: ', Main.Microphone, '\r\nSpeaker: ', Main.Speaker, '\r\nAmp: ',
                      Main.Amp, '\r\nCodec: ', Main.Codec, '\r\nLedR: ', Main.LedR,
                      '\r\nLedG: ', Main.LedG, '\r\nLedB: ', Main.LedB, '\r\nOther: ', Main.Other, '\r\nAudioDiagExt: ',
                      Main.AudioDiagExt)

            except Exception as e:

                print(f"Тип исключения: {type(e).__name__}, сообщение: {str(e)}")
            print(' Total selftests:  ', k)


    def self_count(self, slf_str):

        if 'Bat:1' in slf_str:
            Main.Bat += 1
        if 'Image:1' in slf_str:
            Main.Image += 1
        if 'GSM:1' in slf_str:
            Main.GSM += 1
        if 'GSMAnt:1' in slf_str:
            Main.GSMAnt += 1
        if 'GPS:1' in slf_str:
            Main.GPS += 1
        if 'GPSAnt:1' in slf_str:
            Main.GPSAnt += 1
        if 'GPSValid:1' in slf_str:
            Main.GPSValid += 1
        if 'Accel:1' in slf_str:
            Main.Accel += 1
        if 'BatCharge:1' in slf_str:
            Main.BatCharge += 1
        if 'BBMemory:1' in slf_str:
            Main.BBMemory += 1
        if 'ERAMMemory:1' in slf_str:
            Main.ERAMMemory += 1
        if 'TrackMemory:1' in slf_str:
            Main.TrackMemory += 1
        if 'AccProfMemory:1' in slf_str:
            Main.AccProfMemory += 1
        if 'ExtPwr:1' in slf_str:
            Main.ExtPwr += 1
        if 'ERAKey:1' in slf_str:
            Main.ERAKey += 1
        if 'Microphone:1' in slf_str:
            Main.Microphone += 1
        if 'Speaker:1' in slf_str:
            Main.Speaker += 1
        if 'Amp:1' in slf_str:
            Main.Amp += 1
        if 'Codec:1' in slf_str:
            Main.Codec += 1
        if 'LedR:1' in slf_str:
            Main.LedR += 1
        if 'LedG:1' in slf_str:
            Main.LedG += 1
        if 'LedB:1' in slf_str:
            Main.LedB += 1
        if 'Other:1' in slf_str:
            Main.Other += 1
        if 'AudioDiagExt:1' in slf_str:
            Main.AudioDiagExt += 1

Main().selftest_finder()
