from aiogram import Bot, Dispatcher, F
from aiogram.filters import CommandStart
from aiogram.types import Message
from config import TOKEN
from database import save_user, user_exists
from utility import is_valid_email
import asyncio

bot = Bot(token=TOKEN)
dp = Dispatcher()

user_data = {}  # user_id -> {"username": ..., "email": ..., "password": ...}
    

@dp.message(CommandStart())
async def start(message: Message):
    user_id = message.from_user.id
    # tiene i dati che l’utente ha scritto
    if user_exists(user_id):
        await message.answer("Sei già registrato nel nostro database!")
        return
    user_data[user_id] = {}
    await message.answer("Inserisci il tuo username:")
    
    
@dp.message() #accetta ogni testo affinche non sia start
async def handle_message(message: Message):
    user_id = message.from_user.id
    text = message.text
    
    
    if user_id not in user_data:
        await message.answer("Scrivi /start per iniziare la registrazione.")
        return
    data = user_data[user_id]
    
    
    
    if "username" not in data:
        data["username"] = text
        await message.answer(
        f"Ok perfetto, hai inserito lo username: {text}\nOra mandami la tua email:"
    )
        
        
        
    elif "email" not in data:
        if not is_valid_email(text):
            await message.answer("⚠️ Formato email non valido! Per favore, inserisci un'email corretta (es. nome@esempio.it):")
            return # IMPORTANTE: interrompe l'esecuzione così non salva l'email sbagliata
        data["email"] = text
        await message.answer(
            f"Perfetto, ho salvato la tua email: {text} \nOra mandami la tua password:"
        )    
        
        
    elif "password" not in data:
        data["password"] = text

        username = data["username"]
        email = data["email"]
        password = data["password"]

        save_user(user_id, username, email, password)

        user_data.pop(user_id, None)

        await message.answer("Registrazione completata bro ")
        
    
    
    
    
    
    
    
    
async def main():
    await dp.start_polling(bot)

if __name__ == '__main__':
    try:
        asyncio.run(main())
    except KeyboardInterrupt:
        print("Exit")
    