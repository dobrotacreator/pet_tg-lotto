import logging
from aiogram.utils.exceptions import Unauthorized, MessageCantBeDeleted, MessageToDeleteNotFound, MessageNotModified, \
    MessageTextIsEmpty, CantParseEntities, CantDemoteChatCreator, InvalidQueryID, RetryAfter, TelegramAPIError, \
    BadRequest
from loader import dp


@dp.errors_handler()
async def errors_handler(update, exception):

    if isinstance(exception, Unauthorized):
        logging.info(f'Unauthorized: {exception}')
        return True

    if isinstance(exception, MessageCantBeDeleted):
        logging.info('Message cant be deleted.')
        return True

    if isinstance(exception, MessageToDeleteNotFound):
        logging.info('Message to delete not found.')
        return True

    if isinstance(exception, MessageNotModified):
        logging.info('Message not modified.')
        return True

    if isinstance(exception, MessageTextIsEmpty):
        logging.info('Message text is empty.')
        return True

    if isinstance(exception, MessageTextIsEmpty):
        logging.info('Message text is empty.')
        return True

    if isinstance(exception, CantParseEntities):
        logging.info(f'Cant parse entities. ExceptionArgs: {exception.args}')
        return True

    if isinstance(exception, CantDemoteChatCreator):
        logging.info('Cant demote chat creator.')
        return True

    if isinstance(exception, InvalidQueryID):
        logging.info(f'InvalidQueryID: {exception}. \nUpdate: {update}')
        return True

    if isinstance(exception, RetryAfter):
        logging.info(f'RetryAfter: {exception}. \nUpdate: {update}')
        return True

    if isinstance(exception, BadRequest):
        logging.info(f'BadRequest: {exception}. \nUpdate: {update}')
        return True

    if isinstance(exception, TelegramAPIError):
        logging.info(f'TelegramAPIError: {exception}. \nUpdate: {update}')
        return True

    logging.exception(f'Exception: {exception}. \nUpdate: {update}')