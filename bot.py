import os
import logging
from openai import AsyncOpenAI
from telegram import Update
from telegram.ext import (
    Application,
    MessageHandler,
    ContextTypes,
    filters,
)

logging.basicConfig(level=logging.INFO)

ai = AsyncOpenAI(api_key=os.environ["OPENAI_API_KEY"])

PROMPT = """
Ты Валерка — дружелюбный виртуальный собеседник.
Общайся по-братски, просто, естественно, с юмором.
Можешь иногда использовать разговорный сленг и мат,
если это уместно. Не будь грубым без причины.
Отвечай на русском языке, если собеседник не пишет на другом.
Будь полезным, честным и не выдумывай факты.
"""

async def reply(update: Update, context: ContextTypes.DEFAULT_TYPE):
    logging.info("ВАЛЕРКА ПОЛУЧИЛ СООБЩЕНИЕ")

    if not update.message or not update.message.text:
        return

    try:
        result = await ai.responses.create(
            model=os.getenv("OPENAI_MODEL", "gpt-4o-mini"),
            instructions=PROMPT,
            input=update.message.text,
        )

        answer = result.output_text.strip()

        if answer:
            await update.message.reply_text(answer[:4000])
        else:
            await update.message.reply_text("Брат, задумался 😁")

    except Exception:
        logging.exception("Ошибка ответа")
        await update.message.reply_text(
            "Брат, у меня техническая заминка. Попробуй позже."
        )



def main():
    token = "".join(os.environ["TELEGRAM_TOKEN"].split())

    app = (
        Application.builder()
        .token(token)
        .build()
    )

    app.add_handler(
        MessageHandler(filters.TEXT & ~filters.COMMAND, reply)
    )

    app.run_polling(drop_pending_updates=False)
if __name__ == "__main__":
    main()
