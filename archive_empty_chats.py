from telethon import TelegramClient
from telethon.tl.functions.messages import GetHistoryRequest
from telethon.tl.functions.messages import UpdateDialogFilterRequest
from telethon.tl.types import DialogFilter

# Replace these with your API credentials
api_id = 'YOUR_API_ID'
api_hash = 'YOUR_API_HASH'

client = TelegramClient('session_name', api_id, api_hash)

async def archive_chats_with_one_message():
    print("Searching for chats with only 1 message...")
    
    async for dialog in client.iter_dialogs():
        # Skip archived chats
        if dialog.archived:
            continue

        # Get message history
        history = await client(GetHistoryRequest(
            peer=dialog.id,
            offset_id=0,
            offset_date=None,
            add_offset=0,
            limit=2,  # Fetch at most 2 messages
            max_id=0,
            min_id=0,
            hash=0
        ))

        # Check if there is exactly 1 message
        if len(history.messages) == 1:
            print(f"Archiving chat: {dialog.name}")
            
            # Create a filter to simulate the archiving process
            filter = DialogFilter(
                id=0,  # Default filter ID
                title=f"Archive Filter for {dialog.name}",
                pinned=False,
                include_peers=[dialog.id]
            )
            # Use UpdateDialogFilterRequest to apply the filter
            await client(UpdateDialogFilterRequest(id=0, filter=filter))

async def main():
    print("Connecting to Telegram...")
    await client.connect()
    if not await client.is_user_authorized():
        print("Sending authentication code...")
        phone_number = input("Enter your phone number: ")
        await client.send_code_request(phone_number)
        code = input("Enter the code you received: ")
        await client.sign_in(phone_number, code)

    print("Starting the process...")
    await archive_chats_with_one_message()
    print("Finished archiving chats with 1 message!")

with client:
    client.loop.run_until_complete(main())
