import os
import subprocess

def download_media():
    url = input("Paste YouTube video or playlist URL: ").strip()
    if not url:
        print("Error: URL cannot be empty.")
        return

    print("\nSelect format:")
    print("  [1] Best Video (MP4 - merged via FFmpeg)")
    print("  [2] Audio Only (MP3 - 192kbps)")
    choice = input("Enter choice (1 or 2): ").strip()

    os.makedirs("downloads", exist_ok=True)
    output_template = os.path.join("downloads", "%(title)s.%(ext)s")

    if choice == "2":
        cmd = [
            ".\\yt-dlp.exe",
            "-x",
            "--audio-format", "mp3",
            "--audio-quality", "192K",
            "-o", output_template,
            url,
        ]
    else:
        cmd = [
            ".\\yt-dlp.exe",
            "-f", "bestvideo[ext=mp4]+bestaudio[ext=m4a]/best[ext=mp4]/best",
            "--merge-output-format", "mp4",
            "-o", output_template,
            url,
        ]

    print("\nStarting extraction...\n")
    subprocess.run(cmd)
    print("\nDone! Check the 'downloads/' folder.")

if __name__ == "__main__":
    download_media()