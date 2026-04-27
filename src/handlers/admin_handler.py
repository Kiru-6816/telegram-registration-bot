from telegram import Update, Message, Chat
from telegram.ext import CallbackContext
import mysql.connector
from database.db_connection import create_connection
from .user_handler import UserHandler
import config
import datetime


class AdminHandler:
    async def admin_command(self, update: Update, context: CallbackContext):
        if update.message.from_user.id not in config.ADMIN:
            await update.message.reply_text("You are not authorized to use this command.")
            return
        await update.message.reply_text(
            "Admin commands: /view_users, /validate_payment, /export_data")

    async def view_users(self, update: Update, context: CallbackContext):
        if update.message.from_user.id not in config.ADMIN:
            await update.message.reply_text("You are not authorized to use this command.")
            return
        try:
            connection = create_connection()
            cursor = connection.cursor()
            cursor.execute("SELECT * FROM users")
            users = cursor.fetchall()
            cursor.close()
            connection.close()
        except mysql.connector.Error as err:
            await update.message.reply_text(f"❌ A database error occurred: {str(err)}")
        user_list = "\n".join([str(user) for user in users])
        await update.message.reply_text(f"Registered users:\n{user_list}")

    async def validate_payment(self, update: Update, context: CallbackContext):
        """Admin validates payment and notifies the user to continue registration."""
        if update.message.from_user.id not in config.ADMIN:
            await update.message.reply_text("You are not authorized to use this command.")
            return
        # Extract user ID from the command
        command_parts = update.message.text.split()
        if len(command_parts) < 2:
            await update.message.reply_text("Usage: /validate_payment <User ID>")
            return
        telegram_id = command_parts[1]  # Extract user ID as string
        try:
            telegram_id = int(telegram_id)  # Ensure user ID is an integer
        except ValueError:
            await update.message.reply_text("Invalid User ID format.")
            return
        # Update database
        try:
            connection = create_connection()
            cursor = connection.cursor()
            cursor.execute(
                "UPDATE users SET validated = TRUE WHERE telegram_id = %s", (telegram_id,))
            connection.commit()
            cursor.close()
            connection.close()
        except mysql.connector.Error as err:
            await update.message.reply_text(f"❌ A database error occurred: {str(err)}")

        # Notify the admin
        await update.message.reply_text(f"Payment for User ID {telegram_id} has been validated.")

        # Notify the user
        await context.bot.send_message(
            chat_id=int(telegram_id),  # Use the integer telegram_id
            text="**Your payment has been validated!**"
        )
        await context.bot.send_message(
            chat_id=int(telegram_id),  # Use the integer telegram_id
            text="We need additional data to complete your registration.\n\n Please enter your phone number:"
        )
# await update.message.reply_text("We need additional data to complete your registration.\n"
#     "Please enter your phone number:")
# await context.bot.send_message(text="We need additional data to complete your registration. Please enter your phone number:")
# await update.message.reply_text("We need additional data to complete your registration.\n"
        #     "Please enter your phone number:")
        # await context.bot.send_message(text="We need additional data to complete your registration. Please enter your phone number:")
       # await update.message.reply_text("We need additional data to complete your registration.\n"
        #     "Please enter your phone number:")
        # await context.bot.send_message(text="We need additional data to complete your registration. Please enter your phone number:")
       # await update.message.reply_text("We need additional data to complete your registration.\n"
        #     "Please enter your phone number:")
        # await context.bot.send_message(text="We need additional data to complete your registration. Please enter your phone number:")
        # Move the user back to the phone number step
        user_handler = UserHandler()
        user_update = Update.de_json({
            'update_id': 0,
            'message': {
                'message_id': 0,
                'date': int(datetime.datetime.now().timestamp()),
                'chat': {
                    'id': telegram_id,
                    'type': 'private'
                }
            }
        }, context.bot)
        return await user_handler.phone(user_update, context)

    async def export_data(self, update: Update, context: CallbackContext):
        if update.message.from_user.id not in config.ADMIN:
            await update.message.reply_text("You are not authorized to use this command.")
            return
        connection = create_connection()
        cursor = connection.cursor()
        cursor.execute("SELECT * FROM users")
        users = cursor.fetchall()
        cursor.close()
        connection.close()
        with open('registrations.csv', 'w') as file:
            for user in users:
                file.write(','.join(map(str, user)) + '\n')
        await update.message.reply_text(
            "Data has been exported to registrations.csv")
