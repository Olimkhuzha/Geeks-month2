from abc import ABC, abstractmethod


class File(ABC):
    @abstractmethod
    def open(self):
        pass

    @abstractmethod
    def get_file_info(self):
        pass


class TextFile(File):
    def open(self):
        print("Hi, do you like cats?")

    def get_file_info(self):
        print("Textfile.txt")


class ImageFile(File):
    def open(self):
        print(r"""
         /\_/\
        ( o.o )
         > ^ <
        """)

    def get_file_info(self):
        print("ImageFile.jpeg")


class AudioFile(File):
    def open(self):
        print("Playing: Eminem - Mockingbird")

    def get_file_info(self):
        print("Audiofile.mp3")


class VideoFile(File):
    def open(self):
        print("Video playback: Barcelona - Psg 2017 2nd leg")

    def get_file_info(self):
        print("Video-file.mov")


class ArchiveFile(File):
    def open(self):
        print("World War 1940")


files = [
    TextFile(),
    ImageFile(),
    AudioFile(),
    VideoFile()
]

for file in files:
    file.open()
    file.get_file_info()

# Python выдаёт TypeError, так-как нельзя создавать объекты
# абстрактного класса
try:
    file1 = File()
except TypeError as error:
    print(error)

# Python не даёт создать объект ArchiveFile, потому что в нём
# не реализован метод get_file_info. ArchiveFile наследуется
# от абстрактного класса File, а он обязывает всех наследников
# реализовать оба абстрактных метода: open() и get_file_info().
try:
    file2 = ArchiveFile()
except TypeError as error:
    print(error)