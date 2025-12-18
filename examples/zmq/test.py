import queue
import zmq

from faststream import FastStream
from faststream.zero.broker.broker import ZMQBroker


broker = ZMQBroker(addr="tcp://localhost:5555")
app = FastStream(broker)

broker.subscriber(zmq.SocketType.REP)
def read(message) -> None:
    print(message)


@app.after_startup
async def t():
    await broker.publish("Hi!", '123')
