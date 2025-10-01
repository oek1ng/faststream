from faststream.app import FastStream
from faststream.zero.broker.broker import ZeroBroker


broker = ZeroBroker()
app = FastStream(broker)


# @broker.subscriber("5555")
# def handle(msg: str) -> None:
#     print(msg)

