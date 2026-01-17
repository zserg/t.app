# Telegram Mini App: Deepseek Language Teacher

This is an example of a Telegram Mini App that helps users learn languages.

## Project Structure

*   `/`: Contains the frontend files for the Telegram Mini App (`index.html`, `style.css`, `script.js`).
*   `/backend`: Contains the Python Flask backend.

## How to use

### 1. Backend Setup

The backend is a simple Flask server that acts as a proxy to the Deepseek API.

1.  **Navigate to the backend directory:**
    ```bash
    cd backend
    ```

2.  **Install dependencies:**
    It's recommended to use a virtual environment.
    ```bash
    python -m venv venv
    source venv/bin/activate  # On Windows use `venv\Scripts\activate`
    pip install -r requirements.txt
    ```

3.  **Set up your environment variables:**
    Create a `.env` file by copying the example:
    ```bash
    cp .env.example .env
    ```
    Now, edit the `.env` file. You need to add two values:
    *   Replace `your_deepseek_api_key_here` with your actual **Deepseek API key**.
    *   Replace `your_telegram_bot_token_here` with the **token for your Telegram bot** (from @BotFather). This is required for authenticating requests.

4.  **Run the backend server:**
    ```bash
    flask run --port=5001
    ```
    The backend will now be running at `http://127.0.0.1:5001`.

### 2. Frontend Setup

The frontend is a static web page that you need to host somewhere with HTTPS.

1.  **Host the web app.**
    You need to host the files from the root directory (`index.html`, `style.css`, `script.js`) on a web server that supports HTTPS. For local development, you can use a simple python server, but for use within Telegram, a service like GitHub Pages, Netlify, or Vercel is required.

    *Note: The `script.js` file is configured to talk to the local backend at `http://127.0.0.1:5001`. If you deploy the backend, you'll need to change this URL in `script.js`.*

2.  **Connect to Telegram.**
    *   Talk to [@BotFather](https://t.me/BotFather) on Telegram to create a new bot.
    *   Send the `/newapp` command to @BotFather. It will ask for the URL of your web app. Provide the HTTPS URL from the previous step.
    *   @BotFather will give you a special URL for your Mini App (e.g., `t.me/your_bot/your_app`).

3.  **Launch the App.**
    *   Make sure your backend server from Step 1 is running.
    *   Share the Mini App link from Step 2 with anyone on Telegram. When they open it, your web app will launch inside their Telegram client.

## Authentication

To ensure that requests to your backend are secure and originate from valid Telegram users, you must implement Telegram's authentication mechanism. This involves validating a hash sent by the client.

For a detailed explanation and implementation guide, please see [AUTHENTICATION.md](./AUTHENTICATION.md).

Check out the official documentation for more information: https://core.telegram.org/bots/webapps
