from flask import Flask, render_template, request, send_file, redirect, url_for, flash
import yt_dlp
import os
import uuid

app = Flask(__name__)
app.secret_key = "change-this-key"

DOWNLOAD_DIR = "downloads"
os.makedirs(DOWNLOAD_DIR, exist_ok=True)


def download_video_as_mp4(url: str) -> str:
    unique_name = str(uuid.uuid4())
    output_template = os.path.join(DOWNLOAD_DIR, f"{unique_name}.%(ext)s")

    ydl_opts = {
        "outtmpl": output_template,
        "format": "bestvideo[height<=1080]+bestaudio/best[height<=1080]",
        "merge_output_format": "mp4",
        "noplaylist": True,
        "quiet": True,
    }

    with yt_dlp.YoutubeDL(ydl_opts) as ydl:
        info = ydl.extract_info(url, download=True)
        final_path = ydl.prepare_filename(info)

        # if merged to mp4, fix extension
        base, _ = os.path.splitext(final_path)
        mp4_path = base + ".mp4"

        if os.path.exists(mp4_path):
            return mp4_path
        return final_path


@app.route("/", methods=["GET"])
def index():
    return render_template("index.html")


@app.route("/download", methods=["POST"])
def download():
    url = request.form.get("url", "").strip()

    if not url:
        flash("Please paste a video URL.")
        return redirect(url_for("index"))

    try:
        file_path = download_video_as_mp4(url)
        return send_file(file_path, as_attachment=True)
    except Exception as e:
        flash(f"Download failed: {str(e)}")
        return redirect(url_for("index"))


if __name__ == "__main__":
    app.run(host="127.0.0.1", port=5000, debug=True)