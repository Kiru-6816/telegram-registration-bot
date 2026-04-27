from telegram import Update
import mysql.connector
from telegram.ext import CallbackContext
from database.db_connection import create_connection


class PaymentHandler:
    def process_payment(self, update: Update, context: CallbackContext):
        update.message.reply_text("Please send your payment receipt.")

    async def check_payment_status(self, update: Update, context: CallbackContext):
        try:
            connection = create_connection()
            cursor = connection.cursor()
            cursor.execute("SELECT validated FROM users WHERE telegram_id = %s",
                        (update.message.from_user.id,))
            result = cursor.fetchone()
            if result and result[0]:
                update.message.reply_text("Your payment has been validated.")
            else:
                update.message.reply_text(
                    "Your payment has not been validated yet.")
            cursor.close()
            connection.close()
        except mysql.connector.Error as err:
            await update.message.reply_text(f"❌ A database error occurred: {str(err)}")
