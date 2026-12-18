import random
import tornado.ioloop
import tornado.web
import tornado.websocket


class WebSocketServer(tornado.websocket.WebSocketHandler):
    clients = set()

    def check_origin(self, origin):
        return True

    def open(self):
        WebSocketServer.clients.add(self)
        print(f"WebSocket opened. Total clients: {len(WebSocketServer.clients)}")

    def on_message(self, message):
        print(f"Received message: {message}")
        self.write_message(f"Server echo: {message}")

    def on_close(self):
        WebSocketServer.clients.discard(self)
        print(f"WebSocket closed. Total clients: {len(WebSocketServer.clients)}")

    @classmethod
    def send_random_word(cls):
        if not cls.clients:
            return
        words = ["apple", "banana", "orange", "grape", "melon"]
        selected_word = random.choice(words)
        for client in list(cls.clients):
            try:
                client.write_message(selected_word)
            except Exception as e:
                print(f"Error sending message: {e}")


def make_app():
    return tornado.web.Application([
        (r"/ws", WebSocketServer),
    ])


if __name__ == "__main__":
    app = make_app()
    app.listen(8888)
    print("WebSocket server listening on ws://localhost:8888/ws")

    io_loop = tornado.ioloop.IOLoop.current()
    periodic_callback = tornado.ioloop.PeriodicCallback(
        WebSocketServer.send_random_word, 3000
    )
    periodic_callback.start()
    io_loop.start()