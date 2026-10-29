import yaml
import yt_dlp
import shutil

def ymlExtractor(url: str):
    with open(url.strip()) as fileStream:
        try:
            yamlFile = yaml.safe_load(fileStream)

            print(f"{yamlFile}, {yamlFile}")
            return yamlFile["config"], yamlFile["music"]
        except yaml.YAMLError as exc:
            print(exc)

def processSong(playlistName: str, music: str, base_location: str, songFormat: str):
    cookies_loacation = "ytdlp_resources/youtube-dlp/cookies.txt"
    output_location = f"{base_location}/{playlistName}/%(title)s.%(ext)s"
    print(songFormat)

    deno_path = shutil.which("deno")

    print(cookies_loacation)

    ydl_opts = {
    "format": "bestaudio/best",
    "postprocessors": [{
        "key": "FFmpegExtractAudio",
        "preferredcodec": songFormat,
        "preferredquality": "0",
    }],
    "postprocessor_args": ["-metadata", "title=%(title)s"],  # optional
        "embedthumbnail": True,
        "embedmetadata": True,
        "output": output_location,
        "js_runtimes": {'deno': {'path': f"{deno_path}"}},
        "remote_components": ["ejs:github"],
        'cookiefile': cookies_loacation,
    }

    with yt_dlp.YoutubeDL(ydl_opts) as ydl:
        ydl.download(music)


if __name__ == "__main__":
    file = "tests/test.yml"
    vConfig, vMusic = ymlExtractor(file)

    print(vConfig["base_location"])
    print(vConfig["format"])
    for playlist in vMusic:
        for key, value in playlist.items():
            if isinstance(value, str):
                print("hello")
                processSong(key, value, vConfig["base_location"], vConfig["format"])
            elif isinstance(value, list):
                for key, value2 in playlist.items():
                    for song in value2:
                        processSong(
                            key, song, vConfig["base_location"], vConfig["format"]
                        )
    print("App finished executing")
