# Telegram Mini App Authentication

A crucial aspect of a Telegram Mini App with a backend is ensuring that the requests sent from the frontend to the backend are genuine and originate from a valid Telegram user within the app. Telegram provides a secure mechanism for this using a special data string.

This document outlines the authentication flow between the Mini App frontend and the backend service.

## The Authentication Flow

The authentication process relies on a unique string called `initData` that the Telegram client provides to the Mini App upon initialization.

1.  **Frontend Obtains `initData`**: When the Mini App loads, the Telegram client makes the `initData` string available at `window.Telegram.WebApp.initData`. This string contains user information and, most importantly, a cryptographic hash.

2.  **Frontend Sends `initData` to Backend**: For any request that requires user authentication, the frontend must include this `initData` string. The common practice is to send it in an `Authorization` header.

    ```javascript
    // In script.js
    const tg = window.Telegram.WebApp;

    fetch('http://127.0.0.1:5001/generate', {
        headers: {
            'Authorization': `tma ${tg.initData}`
        }
    });
    ```
    Here, `tma` is used as a scheme name, similar to `Bearer`.

3.  **Backend Validates the Hash**: The backend receives the `initData` string and must verify its integrity to confirm the request is authentic. This is the most critical step.

## Backend Hash Validation (Python Example)

The validation process involves recreating the hash on the backend and comparing it to the hash that was received. If they match, the data is valid.

Here is a breakdown of the validation steps, which would be implemented in your Python backend:

### Step 1: Parse `initData`

The `initData` is a URL query string (e.g., `key1=value1&key2=value2...`). You need to parse it. One of the keys is `hash`; the rest are the data fields to be validated.

### Step 2: Create the `data-check-string`

Collect all key-value pairs from `initData` *except* for the `hash` field. Sort them alphabetically by key and join them into a single string with the format `key=value`, separated by newline characters (`\n`).

### Step 3: Calculate the Secret Key

The hash is an HMAC-SHA256 signature. The key used for this signature is itself derived from your bot's token.

```python
import hmac
import hashlib

# The token you get from @BotFather
BOT_TOKEN = "YOUR_TELEGRAM_BOT_TOKEN"

secret_key = hmac.new(
    key=b"WebAppData",
    msg=BOT_TOKEN.encode(),
    digestmod=hashlib.sha256
).digest()
```

### Step 4: Calculate and Compare Hashes

Finally, calculate the HMAC-SHA256 hash of the `data-check-string` using the `secret_key` and compare it to the `hash` you received.

```python
# data_check_string is from Step 2
# received_hash is the 'hash' value from initData

calculated_hash = hmac.new(
    key=secret_key,
    msg=data_check_string.encode(),
    digestmod=hashlib.sha256
).hexdigest()

if calculated_hash == received_hash:
    # Data is valid and authentic!
    # You can now trust the user data from initData.
    print("Authentication successful!")
else:
    # Data is NOT valid.
    # Reject the request.
    print("Authentication failed!")
```

## Summary

By implementing this validation check in your backend, you create a secure link between the user in the Telegram app and your backend service. Any request that fails this check should be considered unauthorized and rejected.

You would typically implement this logic as a decorator or a middleware function in your Flask (or other framework) application to protect specific endpoints.
