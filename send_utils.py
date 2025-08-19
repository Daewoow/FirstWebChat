from JSONUtils import Utils


class SendUtils:
    @staticmethod
    async def send_welcome_message(current_users, conns, data, ws):
        current_id = data['id']
        conns[ws] = current_id
        current_users[current_id] = ws
        await Utils.send_public_message(current_users, conns,"USER_ENTER", {'id': current_id}, current_id)
        return current_id

    @staticmethod
    async def send_farewell_message(current_users, conns, current_id, ws):
        del conns[ws]
        del current_users[current_id]
        await Utils.send_public_message(current_users, conns,
                                        'USER_LEAVE', {'id': current_id}, None)

    @staticmethod
    async def send_message_in_chat(current_users, conns, data):
        if not data['to']:
            await Utils.send_public_message(current_users, conns,
                                            'MSG', {'id': data['id'],
                                                    'text': data['text']}, data['id'])
        else:
            await Utils.send_private_message(current_users,
                                             data['to'], {'id': data['id'], 'text': data['text']})
