from telegram import Update, error, InlineKeyboardMarkup, InlineKeyboardButton
from telegram.ext import ContextTypes, ConversationHandler
import mysql.connector
from database.db_connection import create_connection
from utils.validators import validate_name, validate_email, validate_phone, validate_age
import config


class UserHandler:
    NAME, RECEIPT, PHONE, EMAIL, AGE, GUARDIAN, GUARDIAN_PHONE, WAITING = range(
        8)

    async def start(self, update: Update, context: ContextTypes.DEFAULT_TYPE) -> int:
        # if update.message.from_user.id not in config.ADMIN:
            await update.message.reply_text("Welcome! Please enter your full name.\n\n Use '/cancel' to cancel your registration.", parse_mode = "Markdown")
            return self.NAME
        # await update.message.reply_text(
        #     " Welcome to the Registration Bot! \n\n" "You have admin access. Use /help to view admin commands.")

    async def name(self, update: Update, context: ContextTypes.DEFAULT_TYPE) -> int:
        name = update.message.text
        if validate_name(name):
            context.user_data['name'] = name
            await update.message.reply_text("Please attach a screenshot of your payment receipt.")
            return self.RECEIPT
        else:
            await update.message.reply_text("Invalid name. Please enter a valid name:")
            return self.NAME

    async def receipt(self, update: Update, context: ContextTypes.DEFAULT_TYPE) -> int:
        """Handlers payment receipt submission and notifies the admin."""
        user_id = update.message.from_user.id

        # Check if it's an image or document
        receipt_file_id = None
        if update.message.photo:
            receipt_file_id = update.message.photo[-1].file_id  # Get highest resolution image
            print(f"Received image receipt: {receipt_file_id}")  # Debugging line
        elif update.message.document:
            receipt_file_id = update.message.document.file_id  # Get document file_id
            print(f"Received document receipt: {receipt_file_id}")  # Debugging line
        else:
            print("❌ No image or document detected")  # Debugging line
            await update.message.reply_text("❌ Please send a valid receipt (image or PDF).")
            return self.RECEIPT
        
        # Save receipt file ID in user data
        context.user_data['receipt'] = receipt_file_id
        print(f"Saving receipt {receipt_file_id} for user {user_id}")  # Debugging line
        # Database connection
        try:
            connection = create_connection()
            if connection is None:
                print("Database connection failed.")  # Debugging line
                return self.RECEIPT
        
            connection = create_connection()
            cursor = connection.cursor()
            cursor.execute("UPDATE users SET receipt = %s WHERE telegram_id = %s", (receipt_file_id, user_id))
            print("Receipt saved to database!")  # Debugging line
            connection.commit()
            cursor.close()
            connection.close()
        except mysql.connector.Error as err:
            print(f" Database error: {str(err)}")  # Debugging line
            await update.message.reply_text(f"❌ A database error occurred: {str(err)}")
            return self.RECEIPT
                # "INSERT INTO users (telegram_id, receipt) VALUES (%s, %s)",
                # (user_id, receipt_file_id)

        # Generate a Telegram-hosted file link
        file = await context.bot.get_file(receipt_file_id)
        file_link = file.file_path  # Direct link to the file

        # Properly escape special characters for Markdown
        escaped_file_link = file_link.replace('.', '\\.').replace('-', '\\-').replace('_', '\\_').replace('(', '\\(').replace(')', '\\)')


        # Message with a clickable text link
        admin_message = (
            f"**New Payment Receipt Received**\n"
            f"**User ID:** {user_id}\n"
            f"📎 [View Receipt]({escaped_file_link})"
        )

        # Send message to admin with MarkdownV2 enabled

        # # Notify the admin
        # admin_message = (
        #     f"**New Payment Receipt Received**\n"
        #     f"**User ID:** {user_id}\n"
        #     f"**Receipt:** (Sent below)"
        # )
        for admin_id in config.ADMIN:
            await context.bot.send_message(chat_id=admin_id, text=admin_message, parse_mode = "MarkdownV2")
            # if update.message.photo:
            #     await context.bot.send_photo(chat_id=admin_id, photo=receipt_file_id)
            # else:
            #     await context.bot.send_document(chat_id=admin_id, document=receipt_file_id)

        # Notify the user
        await update.message.reply_text("✅ Your receipt has been submitted for review. You will receive a confirmation once it's validated.")
        return self.WAITING  # End the process until validation
    


        # # Notify the admin
        # admin_message = (
        #     f"**New Payment Receipt Received**\n"
        #     f"**User ID:** {user_id}\n"
        #     f"**Receipt:**"
        # )
        # try:
        #     for admin_id in config.ADMIN:
        #         await context.bot.send_message(chat_id=admin_id, text=admin_message)
        #         await context.bot.send_message(admin_id, receipt_file_id)
        # except error.BadRequest as e:
        #     print (f"Failing to send message to admin {admin_id}: {e}")
        #     await update.message.reply_text(f"Your receipt hasn't been submitted. Please try again.")

        # # Notify the user
        # await update.message.reply_text("Your receipt has been submitted for review. You will receive a confirmation message once it's validated.")
        # return ConversationHandler.WAITING
        # Stop registration until validation

    # def Your screenshot has been confirmed.
    # We need additional data to complete your registration. \n Please enter your phone number.

    async def phone(self, update: Update, context: ContextTypes.DEFAULT_TYPE) -> int:
        phone = update.message.text
        if validate_phone(phone):
            context.user_data['phone'] = phone
            await update.message.reply_text("Please enter your email address:")
            return self.EMAIL
        else:
            await update.message.reply_text("Invalid phone number. Please enter a valid phone number:")
            return self.PHONE

    async def email(self, update: Update, context: ContextTypes.DEFAULT_TYPE) -> int:
        email = update.message.text
        if validate_email(email):
            context.user_data['email'] = email
            await update.message.reply_text("Please enter your age:")
            return self.AGE
        else:
            await update.message.reply_text("Invalid email address. Please enter a valid email address:")
            return self.EMAIL

    async def age(self, update: Update, context: ContextTypes.DEFAULT_TYPE) -> int:
        age = update.message.text
        if validate_age(age):
            context.user_data['age'] = int(age)
            if int(age) < 18:
                await update.message.reply_text("Please enter your parents' or guardians full name:")
                return self.GUARDIAN
            else:
                return await self.save_registration(update, context)
        else:
            await update.message.reply_text("Invalid age. Please enter a valid age:")
            return self.AGE

    async def guardian(self, update: Update, context: ContextTypes.DEFAULT_TYPE) -> int:
        guardian = update.message.text
        if validate_name(guardian):
            context.user_data['guardian'] = guardian
            await update.message.reply_text("Please enter your guardian's phone number:")
            return self.GUARDIAN_PHONE
        else:
            await update.message.reply_text("Invalid guardian name. Please enter a valid guardian name:")
            return self.GUARDIAN

    async def guardian_phone(self, update: Update, context: ContextTypes.DEFAULT_TYPE) -> int:
        phone = update.message.text
        if validate_phone(phone):
            context.user_data['guardian_phone'] = phone
            return await self.save_registration(update, context)
        else:
            await update.message.reply_text("Invalid phone number. Please enter a valid phone number:")
            return self.GUARDIAN_PHONE




    async def save_registration(self, update: Update, context: ContextTypes.DEFAULT_TYPE) -> int:
        # Save user data to the database
        user_id = update.message.from_user.id
        try:
            connection = create_connection()
            cursor = connection.cursor()
            cursor.execute(
                "INSERT INTO users (telegram_id, name, receipt, phone, email, age, guardian, guardian_phone) VALUES (%s, %s, %s, %s, %s, %s, %s, %s) ON DUPLICATE KEY UPDATE name = VALUES(name), receipt = VALUES(receipt), phone = VALUES(phone), email = VALUES(email), age = VALUES(age), guardian = VALUES(guardian), guardian_phone = VALUES(guardian_phone)",
                (
                    user_id,
                    context.user_data['name'],
                    context.user_data['receipt'],
                    context.user_data['phone'],
                    context.user_data['email'],
                    context.user_data['age'],
                    context.user_data.get('guardian', None),
                    context.user_data.get('guardian_phone', None)
                )
            )
            connection.commit()
            cursor.close()
            connection.close()
        except mysql.connector.Error as err:
            await update.message.reply_text(f"❌ A database error occurred: {str(err)}")
        await update.message.reply_text("Thank you for registering! Your registration is now complete.")
        return ConversationHandler.END
    
    async def cancel(update: Update, context: ContextTypes.DEFAULT_TYPE) -> int:
        """Cancels and properly resets the conversation."""
        context.user_data.clear()  # Clear stored user data
        await update.message.reply_text("Registration cancelled.")
        return ConversationHandler.END  # This ensures the conversation ends



# swap all grade and school order
# :\Users\kirub\AppData\Local\Programs\Python\Python313\Lib\site-packages\telegram\ext\_handlers\conversationhandler.py:891: PTBUserWarning: '<lambda>' returned state Message(channel_chat_created=False, chat=Chat(first_name='Dawit', id=1067054549, type=<ChatType.PRIVATE>, username='Dawitgt1'), date=datetime.datetime(2025, 2, 20, 12, 33, 25, tzinfo=datetime.timezone.utc), delete_chat_photo=False, from_user=User(first_name='TEstTest', id=7672560695, is_bot=True, username='tesssTT_tTTest_bot'), group_chat_created=False, message_id=520, supergroup_chat_created=False, text='Registration cancelled.') which is unknown to the ConversationHandler.
#   self._update_state(new_state, conversation_key, handler)