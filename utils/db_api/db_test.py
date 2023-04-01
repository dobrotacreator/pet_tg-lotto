import asyncio
import sys
import os
sys.path.insert(1, os.path.join(sys.path[0], '../..'))
from utils.db_api import quick_commands as commands
from utils.db_api.db_gino import db
from data import config


async def db_test():
    await db.set_bind(config.POSTGRES_URI)
    await db.gino.drop_all()
    await db.gino.create_all()

    await commands.add_or_update_user(1, 'dsdasdsd', 'sdadas')
    await commands.add_or_update_user(2, 'fghghdsdasdsd', 'sdadas', 1)
    await commands.add_or_update_user(3, 'rdrcfcdsdasdsd', 'sdadas', 1)

    await commands.update_user(1, 'new', 'new')


loop = asyncio.get_event_loop()
loop.run_until_complete(db_test())
