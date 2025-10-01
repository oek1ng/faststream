


from typing import Any
from faststream._internal.endpoint.subscriber.call_item import CallsCollection
from faststream.middlewares.acknowledgement.config import AckPolicy
from faststream.zero.configs.broker import ZeroBrokerConfig
from faststream.zero.subscriber.config import ZeroSubcscriberConfig, ZeroSubscriberSpecificationConfig
from faststream.zero.subscriber.specification import ZeroSubscriberSpecification
from faststream.zero.subscriber.usecase import LogicSubscriber


def create_subscriber(
    endpoint: str,
    *,
    # Subscriber args
    broker_config: "ZeroBrokerConfig",
    # Specification information
    title_: str | None,
    description_: str | None,
) -> LogicSubscriber:
    calls = CallsCollection[Any]()

    specification_config = ZeroSubscriberSpecificationConfig(
        title_=title_,
        description_=description_,
        endpoint=endpoint,
    )

    specification = ZeroSubscriberSpecification(
        specification_config=specification_config,
        calls=calls,
        _outer_config=broker_config,
    )

    subcriber_config = ZeroSubcscriberConfig(
        _outer_config=broker_config,
    )

    return LogicSubscriber(
        config=subcriber_config,
        specification=specification,
        calls=calls,
    )
