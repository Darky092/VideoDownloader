from pytubefix import YouTube
yt = YouTube('link')  
ys = yt.streams.get_highest_resolution()
ys.download()