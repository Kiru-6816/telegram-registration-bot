from telegram.ext import Application, CommandHandler, MessageHandler, CallbackQueryHandler, filters, ConversationHandler
from handlers.user_handler import UserHandler
from handlers.admin_handler import AdminHandler
from handlers.payment_handler import PaymentHandler
from database.db_connection import setup_database
import config


def main():
    # Set up the database
    setup_database()

    application = Application.builder().token(config.TOKEN).build()

    user_handler = UserHandler()
    admin_handler = AdminHandler()
    payment_handler = PaymentHandler()

    # User registration conversation handler
    conv_handler = ConversationHandler(
        entry_points=[CommandHandler('start', user_handler.start)],
        states={
            UserHandler.NAME: [MessageHandler(filters.TEXT & ~filters.COMMAND, user_handler.name)],
            UserHandler.RECEIPT: [MessageHandler(filters.PHOTO | filters.Document.ALL, user_handler.receipt)],
            UserHandler.WAITING: [MessageHandler(filters.TEXT & ~filters.COMMAND, user_handler.phone)],
            UserHandler.PHONE: [MessageHandler(filters.TEXT & ~filters.COMMAND, user_handler.phone)],
            UserHandler.EMAIL: [MessageHandler(filters.TEXT & ~filters.COMMAND, user_handler.email)],
            UserHandler.AGE: [MessageHandler(filters.TEXT & ~filters.COMMAND, user_handler.age)],
            UserHandler.GUARDIAN: [MessageHandler(filters.TEXT & ~filters.COMMAND, user_handler.guardian)],
            UserHandler.GUARDIAN_PHONE: [MessageHandler(filters.TEXT & ~filters.COMMAND, user_handler.guardian_phone)],
            UserHandler.SCHOOL: [MessageHandler(filters.TEXT & ~filters.COMMAND, user_handler.school)],
            UserHandler.GRADE: [MessageHandler(filters.TEXT & ~filters.COMMAND, user_handler.grade),
                                CallbackQueryHandler(user_handler.grade)]
        },
        fallbacks=[CommandHandler('cancel', user_handler.cancel)]
    )

    application.add_handler(conv_handler)

    # Admin commands
    application.add_handler(CommandHandler(
        'help', admin_handler.admin_command))
    application.add_handler(CommandHandler(
        'view_users', admin_handler.view_users))
    application.add_handler(CommandHandler(
        'validate_payment', admin_handler.validate_payment))
    application.add_handler(CommandHandler(
        'export_data', admin_handler.export_data))

    # Payment commands
    application.add_handler(CommandHandler(
        'pay', payment_handler.process_payment))
    application.add_handler(CommandHandler(
        'payment_status', payment_handler.check_payment_status))

    print("Bot is running...")
    application.run_polling()


if __name__ == '__main__':
    main()
