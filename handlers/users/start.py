from aiogram import types
from aiogram.dispatcher.filters import CommandStart
from aiogram.types import CallbackQuery
from loader import dp, bot
from keyboards.default import kb_menu
from utils.db_api import quick_commands
from utils.db_api.schemes.user import User
from keyboards.inline import ikb_start, ikb_start_text
from data import config


async def check_subscription(msg):
    sub = await bot.get_chat_member(chat_id="@", user_id=msg.from_user.id)
    if sub.status != types.ChatMemberStatus.LEFT:
        await bot.send_message(msg.from_user.id, "👋", reply_markup=kb_menu)
        await bot.send_message(
            msg.from_user.id,
            "По статистике, у каждого человека есть минимум пять друзей. И желание заработать 😏",
            reply_markup=kb_menu,
        )
    else:
        await bot.send_message(
            msg.from_user.id,
            "Для продолжения подпишись на канал 👇",
            reply_markup=ikb_start,
        )


@dp.message_handler(CommandStart())
async def command_start(msg: types.Message):
    args = msg.get_args()
    new_args = await quick_commands.check_args(args, msg.from_user.id)
    if new_args != 0 and await User.get(msg.from_user.id) is None:
        if await User.get(new_args):
            inviter = await User.get(new_args)
            if inviter.lvl != 0:
                await quick_commands.add_or_update_user(
                    user_id=msg.from_user.id,
                    user_full_name=msg.from_user.full_name,
                    user_tag=msg.from_user.username,
                    parent_id=0,
                    inviter_id=new_args,
                )
            else:
                await quick_commands.add_or_update_user(
                    user_id=msg.from_user.id,
                    user_full_name=msg.from_user.full_name,
                    user_tag=msg.from_user.username,
                    parent_id=0,
                    inviter_id=0,
                )
            try:
                await bot.send_message(
                    new_args,
                    f"👥 Переход по вашей ссылке:\n┣ID: <code>{msg.from_user.id}</code>\n┣Имя: {msg.from_user.full_name}\n┗Тэг: @{msg.from_user.username}",
                )
                await bot.send_message(
                    config.logging_ids[0],
                    f"👥 Переход по ссылке <i>{inviter.user_full_name}</i> @{inviter.user_tag} <code>{new_args}</code>:\n┣ID: {msg.from_user.id}\n┣Имя: {msg.from_user.full_name}\n┗Тэг: @{msg.from_user.username}",
                )
            except Exception:
                pass
    if new_args == 0 and await User.get(msg.from_user.id) is None:
        try:
            await bot.send_message(
                new_args,
                f"👥 Перешел в бота:\n┣ID: <code>{msg.from_user.id}</code>\n┣Имя: {msg.from_user.full_name}\n┗Тэг: @{msg.from_user.username}",
            )
        except Exception:
            pass

        await quick_commands.add_or_update_user(
            user_id=msg.from_user.id,
            user_full_name=msg.from_user.full_name,
            user_tag=msg.from_user.username,
            parent_id=0,
            inviter_id=0,
        )

    try:
        await quick_commands.update_user_names_and_lang(
            user_id=msg.from_user.id,
            user_full_name=msg.from_user.full_name,
            user_tag=msg.from_user.username,
        )
    except Exception:
        pass

    await check_subscription(msg)


@dp.callback_query_handler(text=ikb_start_text["checking"])
async def checking(call: CallbackQuery):
    await bot.answer_callback_query(call.id)
    await bot.delete_message(call.from_user.id, call.message.message_id)
    await check_subscription(call)
