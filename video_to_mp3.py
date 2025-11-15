import os
import subprocess

files = os.listdir("videos")
for file in files:
    #print(file)
    # tutorial_number = file.split(" [")[0].split(" #")
    file_name = file.split("   ")[0]
    tutorial_number = file.split("#")[1].split(".")[0]
    print(file_name, tutorial_number)
    subprocess.run(["ffmpeg", "-i", f"videos/{file}", f"audios/{tutorial_number}_{file_name}.mp3"])