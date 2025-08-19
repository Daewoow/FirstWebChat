class Utils:
    @staticmethod
    async def send_private_message(current_users, user_id, data):
        ws = current_users.get(user_id, None)
        if ws is not None:
            await ws.send_json({'mtype': 'DM', **data})

    @staticmethod
    async def send_public_message(current_users, conns, mtype, data, except_id):
        for ws in current_users.values():
            if conns[ws] != except_id:
                await ws.send_json({'mtype': mtype, **data})
