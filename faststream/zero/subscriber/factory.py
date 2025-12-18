
from typing import Any
from zmq.constants import SocketType

from faststream._internal.endpoint.subscriber.call_item import CallsCollection
from faststream.zero.configs.broker import ZMQBrokerConfig
from faststream.zero.subscriber.config import ZMQSubscriberConfig, ZMQSubscriberSpecificationConfig
from faststream.zero.subscriber.specification import ZMQSubscriberSpecification
from faststream.zero.subscriber.usecases import LogicSubscriber


def create_subscriber(
    # Subscriber args
    config: "ZMQBrokerConfig",
    socket_type: SocketType,
    addr: str,
    # AsyncAPI args
    title_: str | None = None,
    description_: str | None = None,
    include_in_schema: bool = True,
) -> LogicSubscriber:
    subscriber_config = ZMQSubscriberConfig(
        _outer_config=config,
        addr=addr,
        socket_type=socket_type,
    )
    specification_config = ZMQSubscriberSpecificationConfig(
        title_=title_,
        description_=description_,
        include_in_schema=include_in_schema,
    )
    calls = CallsCollection[Any]()
    specification = ZMQSubscriberSpecification(
        _outer_config=config,
        specification_config=specification_config,
        calls=calls,
    )
    subscriber = LogicSubscriber(
        config=subscriber_config,
        specification=specification,
        calls=calls,
    )

    return subscriber
