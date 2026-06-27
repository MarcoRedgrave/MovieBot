import telebot
import base
import movie_api
from telebot.types import InlineKeyboardMarkup, InlineKeyboardButton

bot = telebot.TeleBot(base.TOKEN)

waiting_users = set()

print("Bot Started")


@bot.message_handler(commands=["start"])
def start(message):

    markup = InlineKeyboardMarkup()

    btn1 = InlineKeyboardButton(
        "🎬 جستجوی فیلم",
        callback_data="search_movie"
    )

    btn2 = InlineKeyboardButton(
        "🍿 10 فیلم برتر",
        callback_data="top_movies"
    )

    markup.add(btn1)
    markup.add(btn2)

    bot.send_message(
        message.chat.id,
        "یکی از گزینه‌ها را انتخاب کنید:",
        reply_markup=markup
    )


@bot.callback_query_handler(func=lambda call: True)
def callback_handler(call):

    bot.answer_callback_query(call.id)

    if call.data == "search_movie":

        waiting_users.add(call.message.chat.id)

        bot.send_message(
            call.message.chat.id,
            "نام فیلم را وارد کنید:"
        )

    elif call.data == "top_movies":

        result = movie_api.get_top_movies()

        if result == "ERROR":
            bot.send_message(
                call.message.chat.id,
                "خطا در دریافت اطلاعات."
            )
            return

        text = "🏆 10 فیلم برتر:\n\n"

        for index, movie in enumerate(result, start=1):
            text += (f"{index}. {movie['title']}\n⭐ {movie['imdb_rating']}\n")

        bot.send_message(
            call.message.chat.id,
            text
        )


@bot.message_handler(func=lambda message: True)
def movie_search(message):

    if message.chat.id not in waiting_users:
        return

    waiting_users.remove(message.chat.id)

    result = movie_api.get_movieinfo_byName(
        message.text
    )

    if result == "ERROR":
        bot.send_message(
            message.chat.id,
            "فیلم پیدا نشد."
        )
        return

    title, year, country, imdb_rate = result

    text = (f"🎬 Title: {title}\n📅 Year: {year}\n🌍 Country: {country}\n⭐ IMDb: {imdb_rate}")

    bot.send_message(message.chat.id,text)


bot.polling()