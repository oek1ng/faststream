from faststream._internal.endpoint.subscriber import SubscriberSpecification
from faststream.zero.configs.broker import ZMQBrokerConfig
from faststream.zero.subscriber.config import ZMQSubscriberSpecificationConfig


class ZMQSubscriberSpecification(
    SubscriberSpecification[
        ZMQBrokerConfig,
        ZMQSubscriberSpecificationConfig,
    ]
):
    pass
