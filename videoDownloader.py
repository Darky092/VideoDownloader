from pytubefix import YouTube
import sys

if len(sys.argv) != 2:
    print("Использование downloader.exe <ссылка_на_YouTube>")
    sys.exit(1)

url = sys.argv[1]
print(f"Загрузка видео {url}")

try:
    yt = YouTube(url)
    ys = yt.streams.get_highest_resolution()
    print(f"Название {yt.title}")
    ys.download()
    print("Видео успешно скачано")
except Exception as e:
    print(f"Ошибка {e}")