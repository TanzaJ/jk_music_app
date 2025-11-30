#!/bin/bash

cd /../../../mnt/c/Users/James\ Kawashima/Videos/yt_liked_videos/

for file in *.mp4; do 
	ffmpeg -i "$file" -q:a 0 -map a -map_metadata 0 -map_chapters 0 "/../../../mnt/c/Users/James Kawashima/Videos/yt_liked_videos_audio/${file%.mp4}.mp3"
done
