# Telegram Registration Bot

A Telegram bot for user registration, admin management, and payment validation, integrated with a MySQL database.

## Features

- User registration with profile information collection
- Payment receipt submission and validation
- Admin commands for user management and statistics
- MySQL database integration for data storage
- Input validation for names, emails, phones, etc.

## Tech Stack

- **Language**: Python
- **Framework**: python-telegram-bot
- **Database**: MySQL
- **Libraries**: mysql-connector-python, python-dotenv

## Installation

1. Clone the repository:
   ```
   git clone https://github.com/Kiru-6816/telegram-registration-bot.git
   cd telegram-registration-bot
   ```

2. Install dependencies:
   ```
   pip install -r requirements.txt
   ```

3. Set up environment variables (see .env.example)

4. Run the bot:
   ```
   python src/bot.py
   ```

## Project Structure

```
telegram-registration-bot/
├── src/
│   ├── bot.py                 # Main entry point for the Telegram bot
│   ├── config.py              # Configuration settings
│   ├── handlers/
│   │   ├── user_handler.py    # Handles user registration commands
│   │   ├── admin_handler.py   # Handles admin commands
│   │   └── payment_handler.py # Manages payment processing
│   ├── database/
│   │   └── db_connection.py   # Manages MySQL database connection
│   └── utils/
│       └── validators.py      # Input validation utilities
├── .env.example               # Environment variables template
├── .gitignore                 # Git ignore rules
├── requirements.txt           # Python dependencies
└── README.md                  # Project documentation
```

## Installation

1. Clone the repository:
   ```
   git clone <repository-url>
   cd telegram-registration-bot
   ```

2. Install dependencies:
   ```
   pip install -r requirements.txt
   ```

3. Set up environment variables:
   - Copy `.env.example` to `.env`
   - Fill in your Telegram bot token, database credentials, and admin ID

4. Set up the database:
   - Ensure MySQL is running
   - The bot will create the necessary tables on first run

## Configuration

Update the `.env` file with:
- `TOKEN`: Your Telegram bot token from BotFather
- `HOST`, `USER`, `PASSWORD`, `NAME`: MySQL database credentials
- `ADMIN`: Telegram user ID(s) of admin(s), comma-separated

## Usage

Run the bot:
```
python src/bot.py
```

### User Commands
- `/start`: Begin registration
- `/pay`: Submit payment receipt
- `/payment_status`: Check payment validation status
- `/cancel`: Cancel registration

### Admin Commands
- `/help`: View admin commands
- `/view_users`: List all registered users
- `/validate_payment <user_id>`: Validate a user's payment
- `/export_data`: Export user data

## Development

- Run `python validate-test.py` to test input validators
- Check `to-do-list.txt` for planned features

## License

This project is open-source. Feel free to use and modify.