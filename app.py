async def on_startup(dp):

    import middlewares
    middlewares.setup(dp)

    from loader import db
    from utils.db_api.db_gino import on_startup
    await on_startup(dp)
    print('Deleting DB...')
    await db.gino.drop_all()
    print('Creating DB...')
    await db.gino.create_all()
    print('PostgeSQL ready!')

    from utils.notify_admins import on_startup_notify
    await on_startup_notify(dp)

    from utils.set_bot_commands import set_default_commands
    await set_default_commands(dp)

    print('Bot running!')


async def on_shutdown(dp):
    import logging
    logging.warning('Shutting down..')

    # Close DB connection (if used)
    await dp.storage.close()
    await dp.storage.wait_closed()

    logging.warning('Bye!')


if __name__ == '__main__':
    from handlers import dp
    from aiogram import executor

    executor.start_polling(dispatcher=dp, on_startup=on_startup, on_shutdown=on_shutdown)