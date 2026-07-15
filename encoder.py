import subprocess, sys

#subprocess.run(["ffmpeg"])

def get_duration(filename):
    result = subprocess.run(
        [
            "ffprobe",
            "-v", "error",
            "-show_entries", "format=duration",
            "-of", "default=noprint_wrappers=1:nokey=1",
            filename,
        ],
        capture_output=True,
        text=True,
    )

    return float(result.stdout)

def calculate_video_bitrate(
    target_mb,
    duration_seconds,
    audio_kbps=128,
):
    total_kbps = (target_mb * 8192) / duration_seconds
    return max(100, int(total_kbps - audio_kbps))

def compress(
    input_file,
    output_file,
    video_kbps,
):
    subprocess.run([
        "ffmpeg",
        "-i", input_file,

        "-c:v", "libsvtav1",
        "-b:v", f"{video_kbps}k",
        "-preset", "4",
        "-pass", "1",
        "-an",
        "-f", "null",
        "/dev/null",
    ])

    subprocess.run([
        "ffmpeg",
        "-i", input_file,

        "-c:v", "libsvtav1",
        "-b:v", f"{video_kbps}k",

        "-c:a", "aac",
        "-b:a", "128k",

        "-pass", "2",
        "-preset", "4",
        output_file,
    ])


#def main():
#    input_file = sys.argv[1] if len(sys.argv) > 1 else "video.mp4"
#    target_mb = float(sys.argv[2]) if len(sys.argv) > 2 else 10.0
#
#    duration = get_duration(input_file)
#    video_kbps = calculate_video_bitrate(target_mb, duration)
#
#    compress(input_file, f"{input_file}.compressed.mp4", video_kbps)
#
#
#
#if __name__ == "__main__":
#    main()