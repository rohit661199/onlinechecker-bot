import os
from telethon import TelegramClient
from telethon.tl.types import UserStatusOnline
from telegram import Update
from telegram.ext import ApplicationBuilder, CommandHandler, ContextTypes

# ========= READ FROM ENVIRONMENT VARIABLES =========
api_id = int(os.environ["API_ID"])        # <- DO NOT put numbers here
api_hash = os.environ["API_HASH"]         # <- DO NOT put hash here
BOT_TOKEN = os.environ["BOT_TOKEN"]       # <- DO NOT put token here
# ==================================================

tele_client = TelegramClient("hybrid_session", api_id, api_hash)


# --------- FUNCTION TO GET ONLINE USERS ----------
async def get_online_users(group_username: str):
    await tele_client.start()
    group = await tele_client.get_entity(group_username)

    online_users = []
    async for user in tele_client.iter_participants(group):
        if isinstance(user.status, UserStatusOnline):
            name = user.first_name or "NoName"
            uname = f"@{user.username}" if user.username else ""
            online_users.append(f"{name} {uname}".strip())

    return online_users


# --------- /online COMMAND ----------
async def online_cmd(update: Update, context: ContextTypes.DEFAULT_TYPE):
    if len(context.args) != 1:
        await update.message.reply_text(
            "Usage:\n/online groupusername\n\nExample:\n/online programminghub"
        )
        return

    group_username = context.args[0]

    try:
        users = await get_online_users(group_username)
        if not users:
            await update.message.reply_text("No users are online right now.")
        else:
            await update.message.reply_text(
                "ONLINE USERS:\n\n" + "\n".join(users)
            )
    except Exception as e:
        await update.message.reply_text(f"Error:\n{e}")


# --------- MAIN ----------
def main():
    app = ApplicationBuilder().token(BOT_TOKEN).build()
    app.add_handler(CommandHandler("online", online_cmd))
    print("Bot is running...")
    app.run_polling()


if __name__ == "__main__":
    main()
