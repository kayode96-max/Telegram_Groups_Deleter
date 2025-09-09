from telethon import TelegramClient
from telethon.tl.functions.messages import CreateFolderRequest
from telethon.tl.functions.messages import EditChatFolderRequest

# Replace with your API credentials
api_id = 'YOUR_API_ID'
api_hash = 'YOUR_API_HASH'

client = TelegramClient('session_name', api_id, api_hash)

async def group_bots_in_folder():
    # Fetch all dialogs (chats)
    bots = []
    async for dialog in client.iter_dialogs():
        if dialog.is_bot:  # Check if the chat is a bot
            bots.append(dialog.id)

    # Create a folder for bots
    if bots:
        folder = await client(CreateFolderRequest('Bots', bots))
        print("Bots folder created successfully!")
    else:
        print("No bots found.")

async def main():
    await client.connect()
    if not await client.is_user_authorized():
        print("Please log in first.")
        return
    await group_bots_in_folder()

with client:
    client.loop.run_until_complete(main())
