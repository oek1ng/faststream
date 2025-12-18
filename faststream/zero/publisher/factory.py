


from collections.abc import Sequence
from typing import Any
from zmq import SocketType
from faststream._internal.types import PublisherMiddleware
from faststream.zero.configs.broker import ZMQBrokerConfig
from faststream.zero.publisher.config import ZMQPusblisherConfig, ZMQPusblisherSpecificationConfig
from faststream.zero.publisher.specification import ZMQPublisherSpecification
from faststream.zero.publisher.usecase import LogicPublisher


def create_publisher(
    # Publisher args
    middlewares: Sequence["PublisherMiddleware"],
    config: "ZMQBrokerConfig",
    socket_type: SocketType,
    addr: str,
    # AsyncAPI args
    title_: str | None,
    description_: str | None,
    include_in_schema: bool,
    schema: Any | None,
) -> LogicPublisher:
    publisher_config = ZMQPusblisherConfig(
        _outer_config=config,
        middlewares=middlewares,
    )
    specification_config = ZMQPusblisherSpecificationConfig(
        title_=title_,
        description_=description_,
        include_in_schema=include_in_schema,
        schema_=schema,
    )
    specification = ZMQPublisherSpecification(
        _outer_config=config,
        specification_config=specification_config,
    )
    publisher = LogicPublisher(
        config=publisher_config,
        specification=specification,
    )

    return publisher
