from re import Pattern
from typing import Any, Optional

from zmq import Frame

from faststream._internal.basic_types import DecodedMessage
from faststream.kafka.message import StreamMessage
from faststream.message import decode_message


class ZMQParser:
    """A class to parse Kafka messages."""

    def __init__(
        self,
        msg_class: type[Frame],
        regex: Optional["Pattern[str]"],
    ) -> None:
        self.msg_class = msg_class
        self.regex = regex

    async def decode_message(
        self,
        msg: "StreamMessage[Any]",
    ) -> "DecodedMessage":
        return decode_message(msg)

    async def parse_message(
        self,
        message: "Frame",
    ) -> Frame:

        return message