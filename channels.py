from telethon import TelegramClient

# Replace these with your API details
api_id = 'YOUR_API_ID'
api_hash = 'YOUR_API_HASH'
phone_number = 'YOUR_PHONE_NUMBER'  # Include country code, e.g., +1234567890

client = TelegramClient('session_name', api_id, api_hash)

async def leave_channels():
    async for dialog in client.iter_dialogs():
        if dialog.is_channel and not dialog.is_group:  # Only target channels
            print(f"Leaving channel: {dialog.name}")
            await client.delete_dialog(dialog.id)

async def main():
    print("Connecting to Telegram...")
    await client.connect()
    if not await client.is_user_authorized():
        print("Sending authentication code...")
        await client.send_code_request(phone_number)
        code = input("Enter the code you received: ")
        await client.sign_in(phone_number, code)

    print("Starting to leave all channels...")
    await leave_channels()
    print("Finished leaving all channels.")

with client:
    client.loop.run_until_complete(main())
