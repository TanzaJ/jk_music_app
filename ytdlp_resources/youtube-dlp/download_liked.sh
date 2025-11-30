#!/bin/bash
echo "Starting process" 
cp ../../mnt/c/Users/James\ Kawashima/Downloads/cookies.txt youtube-dlp
sudo yt-dlp --embed-metadata --embed-chapters --embed-subs --embed-thumbnail --cookies ./youtube-dlp/cookies.txt -f 'bestvideo+bestaudio' --merge-output-format mp4 --restrict-filenames -o './youtube-dlp/videos/%(title)s.%(ext)s' "https://www.youtube.com/playlist?list=LL"
echo "done"
