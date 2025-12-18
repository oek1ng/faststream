


from faststream._internal.endpoint.publisher import PublisherSpecification
from faststream.zero.configs.broker import ZMQBrokerConfig
from faststream.zero.publisher.config import ZMQPusblisherSpecificationConfig


class ZMQPublisherSpecification(
    PublisherSpecification[
        ZMQBrokerConfig,
        ZMQPusblisherSpecificationConfig,
    ]
):
    pass