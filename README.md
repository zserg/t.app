# Telegram Mini App Example

This is a simple example of a Telegram Mini App.

## Files

*   `index.html`: The main HTML file for the web app.
*   `style.css`: Basic styles for the web app. It uses Telegram's theme variables to adapt to the user's Telegram theme.
*   `script.js`: Contains the JavaScript code to interact with the Telegram Mini App API. It initializes the app and handles the "Close" button.

## How to use

1.  **Host this web app.** You need to host these files on a web server with HTTPS. A service like GitHub Pages, Netlify, or Vercel is perfect for this.
2.  **Create a Telegram Bot.** Talk to [@BotFather](https://t.me/BotFather) on Telegram to create a new bot.
3.  **Set up the Mini App.** Once you have your bot, send the `/newapp` command to @BotFather. It will ask for the URL of your web app. Provide the HTTPS URL from step 1.
4.  **Get the Mini App URL.** @BotFather will give you a special URL for your Mini App (e.g., `t.me/your_bot/your_app`).
5.  **Share the link.** You can share this link with anyone on Telegram. When they open it, your web app will launch inside their Telegram client.

##
This is a barebones example. You can expand it by adding more features and interacting further with the Telegram Mini App API.
Check out the official documentation for more information: https://core.telegram.org/bots/webapps
