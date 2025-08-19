import json
from aiohttp import web
from send_utils import SendUtils


class WSChat:
    def __init__(self, host='0.0.0.0', port=8080):
        self.host = host
        self.port = port
        self.conns = {}
        self.current_users = {}

    async def main_page(self, request):
        return web.FileResponse('./index.html')

    async def handle(self, request):
        try:
            ws = web.WebSocketResponse()
            await ws.prepare(request)
            current_id = None
            self.conns[ws] = None

            async for msg in ws:
                if msg.data == 'ping':
                    await ws.send_str('pong')

                else:
                    data = json.loads(msg.data)

                    if data['mtype'] == "INIT":
                        current_id = await SendUtils.send_welcome_message(self.current_users, self.conns, data, ws)

                    elif data['mtype'] == 'TEXT':
                        await SendUtils.send_message_in_chat(self.current_users, self.conns, data)

            await SendUtils.send_farewell_message(self.current_users, self.conns, current_id, ws)
        except ConnectionResetError:
            pass

    def run(self):
        app = web.Application()
        app.router.add_get('/', self.main_page)
        app.router.add_get('/chat', self.handle)
        web.run_app(app, host=self.host, port=self.port)


if __name__ == '__main__':
    WSChat().run()
