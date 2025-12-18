from typing import Any, Optional

from fast_depends.library.serializer import SerializerProto
from zmq import Frame

from faststream._internal.endpoint.utils import ParserComposition
from faststream._internal.producer import ProducerProto
from faststream._internal.types import CustomCallable
from faststream.zero.parser import ZMQParser
from faststream.zero.response import ZMQPublishCommand


class ZMQFastProducer(ProducerProto[ZMQPublishCommand]):

    def request(self, cmd: ZMQPublishCommand) -> Any:
        ...

    def publish(self, cmd: ZMQPublishCommand) -> Any:
        ...


class ZMQFastProducerImpl(ZMQFastProducer):

     def __init__(
        self,
        parser: Optional["CustomCallable"],
        decoder: Optional["CustomCallable"],
    ) -> None:
        self.serializer: SerializerProto | None = None

        # NOTE: register default parser to be compatible with request
        default = ZMQParser(msg_class=Frame, regex=None)
        self._parser = ParserComposition(parser, default.parse_message)
        self._decoder = ParserComposition(decoder, default.decode_message)