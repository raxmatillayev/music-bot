import asyncio
import os
import yt_dlp

from aiogram import Bot, Dispatcher, types
from aiogram.filters import CommandStart
from aiogram.types import FSInputFile

BOT_TOKEN = "8424011793:AAET_O2D32NRRxsKt-V-xT6K2l7NmaW5Z3I"

bot = Bot(token=BOT_TOKEN)
dp = Dispatcher()

cache = {}


# 🔎 SEARCH (TOP 1 FAST STYLE)
def search_music(query):
    ydl_opts = {
        'quiet': True,
        'default_search': 'ytsearch1'
    }

    with yt_dlp.YoutubeDL(ydl_opts) as ydl:
        info = ydl.extract_info(query, download=False)
        return info['entries'][0]


# 🎧 DOWNLOAD MP3
def download_music(video):
    video_id = video["id"]

    if video_id in cache:
        return cache[video_id]

    ydl_opts = {
        'format': 'bestaudio/best',
        'outtmpl': '%(id)s.%(ext)s',
        'quiet': True,
        'postprocessors': [{
            'key': 'FFmpegExtractAudio',
            'preferredcodec': 'mp3',
            'preferredquality': '192',
        }],
    }

    with yt_dlp.YoutubeDL(ydl_opts) as ydl:
        url = f"https://www.youtube.com/watch?v={video_id}"
        info = ydl.extract_info(url, download=True)

        filename = ydl.prepare_filename(info)
        mp3_file = filename.rsplit(".", 1)[0] + ".mp3"

        cache[video_id] = mp3_file
        return mp3_file


# 👋 START
@dp.message(CommandStart())
async def start(message: types.Message):
    await message.answer("🎧 VK STYLE MUSIC BOT\n\nQo‘shiq nomini yozing 🔎")


# 🎵 MUSIC HANDLER
@dp.message()
async def music_handler(message: types.Message):
    if message.text.startswith("/"):
        return

    await message.answer("🔎 Qidirilmoqda...")

    try:
        video = search_music(message.text)

        file_path = download_music(video)

        audio = FSInputFile(file_path)

        await message.answer_audio(
            audio=audio,
            caption=f"🎧 {video['title']}"
        )

        os.remove(file_path)

    except Exception as e:
        print(e)
        await message.answer("❌ Topilmadi")


# 🚀 RUN
async def main():
    await dp.start_polling(bot)


if __name__ == "__main__":
    asyncio.run(main())