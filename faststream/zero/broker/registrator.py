from collections.abc import Sequence
from typing import Annotated, Any, cast, overload, override
from typing_extensions import deprecated
from zmq import Frame
from zmq.constants import SocketType

from faststream._internal.broker.registrator import Registrator
from faststream._internal.types import PublisherMiddleware
from faststream.zero.configs.broker import ZMQBrokerConfig
from faststream.zero.subscriber.factory import create_subscriber
from faststream.zero.subscriber.usecases import LogicSubscriber
from faststream.zero.publisher.usecase import LogicPublisher
from faststream.zero.publisher.factory import create_publisher

class ZMQRegistrator(Registrator[Frame, ZMQBrokerConfig]):

    @override
    def subscriber(
        self,
        socket_type: SocketType,
        addr: str = "tcp://*:5555",
        # AsyncAPI args
        title: str | None = None,
        description: str | None = None,
        include_in_schema: bool = True,
    ) -> LogicSubscriber:
        subscriber = create_subscriber(
            socket_type=socket_type,
            addr=addr,
            title_=title,
            description_=description,
            include_in_schema=include_in_schema,
            config=cast(ZMQBrokerConfig, self.config),
        )
        super().subscriber(subscriber, persistent=True)
        return subscriber

    @override
    def publisher(
        self,
        socket_type: SocketType,
        addr: str = "tcp://localhost:5555",
        # AsyncAPI args
        title: str | None = None,
        description: str | None = None,
        include_in_schema: bool = True,
        schema: Any | None = None,
        middlewares: Annotated[
            Sequence["PublisherMiddleware"],
            deprecated(
                "This option was deprecated in 0.6.0. Use router-level middlewares instead."
                "Scheduled to remove in 0.7.0",
            ),
        ] = (),
    ) -> LogicPublisher:
        publisher = create_publisher(
            socket_type=socket_type,
            addr=addr,
            title_=title,
            description_=description,
            include_in_schema=include_in_schema,
            config=cast(ZMQBrokerConfig, self.config),
            middlewares=middlewares,
            schema=schema,
        )

        super().publisher(publisher=publisher, persistent=True)

        return publisher