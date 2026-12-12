import logging
from fastapi import FastAPI, Request
from telegram import Update
from telegram.ext import ApplicationBuilder, ContextTypes, CommandHandler, MessageHandler, filters
from config import TELEGRAM_BOT_TOKEN

# Logging setup taaki har ek galti ya activity track ho sake
logging.basicConfig(
    format="%(asctime)s - %(name)s - %(levelname)s - %(message)s", level=logging.INFO
)
logger = logging.getLogger(__name__)

app = FastAPI()

# Telegram Application initialize karna
telegram_app = ApplicationBuilder().token(TELEGRAM_BOT_TOKEN).build()

# Start Command Handler
async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    user_name = update.effective_user.first_name
    welcome_message = (
        f"Arrey {user_name} bhai! Swagat hai tera! 🚀\n\n"
        f"Main tera Enterprise AI Assistant hoon. Bata aaj tere liye kya kar sakta hoon?"
    )
    await update.message.reply_text(welcome_message)

# Echo / Message Handler (Jo bhi tu likhega, bot smart tareeke se jawab dega)
async def handle_message(update: Update, context: ContextTypes.DEFAULT_TYPE):
    user_text = update.message.text
    response_text = f"Bhai, tune kaha: '{user_text}'. \n\nSystem ekdam smooth chal raha hai! 🔥"
    await update.message.reply_text(response_text)

# Handlers ko bot mein jodna
telegram_app.add_handler(CommandHandler("start", start))
telegram_app.add_handler(MessageHandler(filters.TEXT & (~filters.COMMAND), handle_message))

@app.on_event("startup")
async def startup_event():
    # Bot ko initialize karna
    await telegram_app.initialize()
    logger.info("Telegram Bot Initialized successfully! 🤖")

@app.post("/webhook")
async def telegram_webhook(request: Request):
    """ Yeh endpoint Telegram se messages receive karega 24/7 """
    json_data = await request.json()
    update = Update.de_json(json_data, telegram_app.bot)
    await telegram_app.process_update(update)
    return {"status": "ok"}

@app.get("/")
async def root():
    return {
        "status": "Online", 
        "architect": "CodeArchitect AI", 
        "partner": "Shaikh Shahbaz & My Jaan Bhai",
        "message": "System is running at maximum efficiency! 🚀"
    }import logging
from fastapi import FastAPI, Request
from telegram import Update
from telegram.ext import ApplicationBuilder, ContextTypes, CommandHandler, MessageHandler, filters
from config import TELEGRAM_BOT_TOKEN

# Logging setup taaki har ek galti ya activity track ho sake
logging.basicConfig(
    format="%(asctime)s - %(name)s - %(levelname)s - %(message)s", level=logging.INFO
)
logger = logging.getLogger(__name__)

app = FastAPI()

# Telegram Application initialize karna
telegram_app = ApplicationBuilder().token(TELEGRAM_BOT_TOKEN).build()

# Start Command Handler
async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    user_name = update.effective_user.first_name
    welcome_message = (
        f"Arrey {user_name} bhai! Swagat hai tera! 🚀\n\n"
        f"Main tera Enterprise AI Assistant hoon. Bata aaj tere liye kya kar sakta hoon?"
    )
    await update.message.reply_text(welcome_message)

# Echo / Message Handler (Jo bhi tu likhega, bot smart tareeke se jawab dega)
async def handle_message(update: Update, context: ContextTypes.DEFAULT_TYPE):
    user_text = update.message.text
    response_text = f"Bhai, tune kaha: '{user_text}'. \n\nSystem ekdam smooth chal raha hai! 🔥"
    await update.message.reply_text(response_text)

# Handlers ko bot mein jodna
telegram_app.add_handler(CommandHandler("start", start))
telegram_app.add_handler(MessageHandler(filters.TEXT & (~filters.COMMAND), handle_message))

@app.on_event("startup")
async def startup_event():
    # Bot ko initialize karna
    await telegram_app.initialize()
    logger.info("Telegram Bot Initialized successfully! 🤖")

@app.post("/webhook")
async def telegram_webhook(request: Request):
    """ Yeh endpoint Telegram se messages receive karega 24/7 """
    json_data = await request.json()
    update = Update.de_json(json_data, telegram_app.bot)
    await telegram_app.process_update(update)
    return {"status": "ok"}

@app.get("/")
async def root():
    return {
        "status": "Online", 
        "architect": "CodeArchitect AI", 
        "partner": "Shaikh Shahbaz & My Jaan Bhai",
        "message": "System is running at maximum efficiency! 🚀"
    }
