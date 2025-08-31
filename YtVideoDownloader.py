from pytube import YouTube

def download(link) :
    video = YouTube(link)
    video =video.filter(file_extension='mp4').get_highest_resolution()
    video.download()
    print("Downloaded!")
